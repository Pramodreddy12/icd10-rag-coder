# syntax=docker/dockerfile:1
# API image (also runs the Streamlit UI with a different command, see docker-compose.yml).
#
#   docker build -t icd10-coder .
#   docker run -p 8000:8000 -e DATABASE_URL=... -e LLM_API_KEY=... icd10-coder
#
# Layer order matters for build speed: dependencies change rarely and take
# minutes to install, source code changes often. So dependencies are installed
# first from the lock file alone, and the source is copied after; editing code
# reuses the cached dependency layer.

FROM python:3.12-slim

# uv, pinned to the version that wrote uv.lock.
COPY --from=ghcr.io/astral-sh/uv:0.13.9 /uv /usr/local/bin/uv

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    HF_HOME=/models \
    PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Non-root user, created first so the folders it writes to can be owned by it
# without a later `chown -R` (which would copy the files into a new layer).
# data/cache is where LLM responses are cached; /models holds the embedding model.
RUN useradd --create-home app \
 && mkdir -p /models /app/data/cache \
 && chown -R app /models /app/data

# 1. Dependencies only (cached unless pyproject.toml / uv.lock change).
#    --locked: fail if the lock is out of date instead of silently re-resolving.
#    The cache mount keeps uv's download cache OUT of the image (it added
#    ~1.6 GB to the layer) while still reusing it across builds.
COPY pyproject.toml uv.lock README.md ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-install-project

# 2. Bake the embedding model into the image, so containers start without
#    downloading it (and work without internet access to Hugging Face).
USER app
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('BAAI/bge-small-en-v1.5')"
USER root

# 3. The project itself.
COPY src ./src
COPY ui ./ui
COPY data/eval ./data/eval
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev

USER app

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=60s \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
CMD ["uvicorn", "icd10_coder.api:app", "--host", "0.0.0.0", "--port", "8000"]
