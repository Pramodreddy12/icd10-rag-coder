"""End-to-end eval: give the pipeline each WHOLE note, compare its codes to the gold codes.

Usage:  uv run python scripts/eval_pipeline.py top20           # 20 candidates, no reranker
        uv run python scripts/eval_pipeline.py top5            # 5 candidates, no reranker
        uv run python scripts/eval_pipeline.py rerank-top5     # 5 candidates after reranking

The LLM comes from settings (.env), and environment variables override .env, so
a local model needs no file edits (PowerShell):
    $env:LLM_BASE_URL="http://localhost:11434/v1"; $env:LLM_API_KEY="ollama"; $env:LLM_MODEL="qwen3.5:4b"

Unlike the retrieval eval, nothing is given to the pipeline except the note:
it has to find the conditions itself, so this measures the real task.

Metrics (micro-averaged: pooled over all codes in all notes):
  precision  of the codes we output, how many are correct?   (wrong codes = billing risk)
  recall     of the gold codes, how many did we output?      (missed codes = lost revenue)
  F1         harmonic mean of the two; one number for comparing configs
Also counted:
  negation errors   a code whose evidence quotes something the note says NOT to code
  rejected          outputs the validator blocked (codes not offered, evidence not in note)
  abstentions       concepts where the model said "no confident code"
"""

import os
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from icd10_coder import llm
from icd10_coder.evalset import EvalNote, load_eval_set, validate
from icd10_coder.pipeline import PipelineResult, code_note

CONFIGS = {
    "top20": dict(n_candidates=20, use_reranker=False),
    "top10": dict(n_candidates=10, use_reranker=False),
    "top5": dict(n_candidates=5, use_reranker=False),
    "rerank-top5": dict(n_candidates=5, use_reranker=True),
}
REPORTS = Path(__file__).resolve().parent.parent / "reports"
# Notes processed in parallel. Hosted APIs are network-bound, so parallel calls
# help; a local model on one GPU mostly queues them, so keep this small.
WORKERS = int(os.environ.get("EVAL_WORKERS", "4"))


def run_one(note: EvalNote, config: dict) -> tuple[PipelineResult, float]:
    start = time.perf_counter()
    result = code_note(note.note, **config)
    return result, time.perf_counter() - start


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "top20"
    config = CONFIGS[name]

    notes = load_eval_set()
    problems = validate(notes)
    if problems:
        raise SystemExit("Eval set is invalid:\n" + "\n".join(problems))

    with ThreadPoolExecutor(WORKERS) as pool:
        outputs = list(pool.map(lambda n: run_one(n, config), notes))

    tp = fp = fn = 0
    tag_hits: dict[str, list[int]] = {}
    negation_errors, rejected, abstentions, per_note = [], [], [], []
    for note, (result, seconds) in zip(notes, outputs):
        gold = {c for d in note.diagnoses for c in d.codes}
        pred = {c.code for c in result.codes}
        tp += len(gold & pred)
        fp += len(pred - gold)
        fn += len(gold - pred)
        for d in note.diagnoses:
            for c in d.codes:
                tag_hits.setdefault(d.tag, []).append(int(c in pred))
        for c in result.codes:
            if any(p.lower() in c.evidence.lower() for p in note.not_coded):
                negation_errors.append((note.id, c.code, c.evidence))
        rejected += [(note.id, code, why) for code, why in result.rejected]
        abstentions += [(note.id, q, why) for q, why in result.abstentions]
        if gold != pred:
            per_note.append((note.id, sorted(gold - pred), sorted(pred - gold), result))

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    secs = sorted(s for _, s in outputs)

    lines = [
        f"# Pipeline eval: `{name}` ({config})",
        "",
        f"Model: `{llm.settings.llm_model}`. {len(notes)} notes, {tp + fn} gold codes, {tp + fp} predicted.",
        "",
        "| precision | recall | F1 | exact notes | negation errors | rejected | abstentions |",
        "|---|---|---|---|---|---|---|",
        f"| {precision:.2f} | {recall:.2f} | {f1:.2f} | {len(notes) - len(per_note)}/{len(notes)}"
        f" | {len(negation_errors)} | {len(rejected)} | {len(abstentions)} |",
        "",
        "Recall by tag: "
        + ", ".join(f"{t} {sum(v) / len(v):.2f}" for t, v in sorted(tag_hits.items())),
        "",
        f"Seconds per note: mean {statistics.mean(secs):.1f}, p95 {secs[int(0.95 * len(secs)) - 1]:.1f}"
        f" (cached LLM calls are near-instant). LLM calls: {llm.usage.calls} new,"
        f" {llm.usage.cache_hits} cached; tokens in/out: {llm.usage.prompt_tokens:,} / {llm.usage.completion_tokens:,}.",
        "",
        "## Notes with errors",
        "",
        "| note | missed (gold not predicted) | extra (predicted not gold) | extracted concepts |",
        "|---|---|---|---|",
    ]
    for nid, missed, extra, result in per_note:
        concepts = "; ".join(c.quote for c in result.concepts)
        lines.append(f"| {nid} | {', '.join(missed)} | {', '.join(extra)} | {concepts} |")
    for title, rows in [
        ("Negation errors", negation_errors),
        ("Rejected by validator", rejected),
        ("Abstentions", abstentions),
    ]:
        lines += ["", f"## {title}", ""] + [f"- {' | '.join(map(str, r))}" for r in rows]

    report = "\n".join(lines) + "\n"
    REPORTS.mkdir(exist_ok=True)
    model_slug = llm.settings.llm_model.replace("/", "_").replace(":", "-")
    out = REPORTS / f"pipeline_{name}_{model_slug}.md"
    out.write_text(report, encoding="utf-8", newline="\n")
    print(report)
    print(f"Saved {out.relative_to(REPORTS.parent)}")


if __name__ == "__main__":
    main()
