"""Call the LLM and get back validated, structured JSON.

Any OpenAI-compatible API works: Google Gemini (default), Groq, or a local
model served by Ollama (http://localhost:11434/v1). Only settings change. Three concerns live here
so the pipeline code can stay about clinical coding:

1. Structured output. We send a JSON Schema (generated from a Pydantic model)
   as `response_format`, so the API constrains the model to valid JSON of that
   shape. We still validate the reply with Pydantic: never trust the model to
   obey the schema perfectly.

2. Caching. The same prompt to the same model at temperature 0 is cached on
   disk (data/cache/llm/). Re-running an eval costs nothing and is reproducible,
   and stays inside free-tier rate limits.

3. Retries. Rate-limit (429) and server (5xx) errors are retried with
   exponential backoff: wait 2s, 4s, 8s ... Errors that retrying can't fix (bad
   request, bad key) fail immediately.
"""

import hashlib
import json
import threading
import time
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import TypeVar

import openai
from openai import OpenAI
from pydantic import BaseModel, ValidationError

from icd10_coder.config import settings

CACHE_DIR = Path(__file__).resolve().parents[2] / "data" / "cache" / "llm"
MAX_RETRIES = 6

T = TypeVar("T", bound=BaseModel)


@dataclass
class Usage:
    """Running totals, so evals can report calls, cache hits and tokens."""

    calls: int = 0
    cache_hits: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0


usage = Usage()
_usage_lock = threading.Lock()  # the eval runs notes in parallel threads


@lru_cache(maxsize=1)
def get_client() -> OpenAI:
    if not settings.llm_api_key:
        raise SystemExit("LLM_API_KEY is empty. Add it to .env (see .env.example).")
    return OpenAI(base_url=settings.llm_base_url, api_key=settings.llm_api_key, timeout=600)
    # 600 s: a local model on a laptop GPU can take minutes for a long prompt.


def complete_json(system: str, user: str, schema: type[T], model: str | None = None) -> T:
    model = model or settings.llm_model
    json_schema = schema.model_json_schema()

    extra = {}
    if settings.llm_reasoning_effort:
        extra["reasoning_effort"] = settings.llm_reasoning_effort

    # Only add `extra` to the key when used, so existing cache entries stay valid.
    key_parts = [model, system, user, json_schema] + ([extra] if extra else [])
    key_src = json.dumps(key_parts, sort_keys=True)
    cache_file = CACHE_DIR / f"{hashlib.sha256(key_src.encode()).hexdigest()}.json"
    if cache_file.exists():
        with _usage_lock:
            usage.cache_hits += 1
        return schema.model_validate_json(cache_file.read_text(encoding="utf-8"))

    for attempt in range(MAX_RETRIES):
        try:
            response = get_client().chat.completions.create(
                model=model,
                temperature=0,  # most deterministic output; we want consistency, not creativity
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                response_format={
                    "type": "json_schema",
                    "json_schema": {"name": schema.__name__, "schema": json_schema},
                },
                **extra,
            )
            content = response.choices[0].message.content or ""
            result = schema.model_validate_json(content)  # raises if shape is wrong
            break
        except openai.RateLimitError as e:
            # A per-DAY quota won't recover in seconds: retrying just burns time.
            if "PerDay" in e.response.text:
                raise SystemExit(
                    f"Daily request quota for {model} is used up (free tier). It resets at "
                    "midnight Pacific. Options: wait, switch LLM_MODEL, or enable billing. "
                    "Calls made so far are cached and won't be repeated."
                ) from None
            if attempt == MAX_RETRIES - 1:
                raise
            time.sleep(2 ** (attempt + 1))
        except (openai.APIConnectionError, openai.InternalServerError):
            if attempt == MAX_RETRIES - 1:
                raise
            time.sleep(2 ** (attempt + 1))
        except ValidationError:
            # Rare with schema-constrained output; one retry, then give up loudly.
            if attempt >= 1:
                raise
    with _usage_lock:
        usage.calls += 1
        if response.usage:
            usage.prompt_tokens += response.usage.prompt_tokens
            usage.completion_tokens += response.usage.completion_tokens

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(content, encoding="utf-8")
    return result
