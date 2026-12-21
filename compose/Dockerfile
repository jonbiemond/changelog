# Stage 1: Base build stage
FROM ghcr.io/astral-sh/uv:python3.15-trixie-slim AS builder

ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=0

WORKDIR /app

# Set environment variables to optimize Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1 

# Install requirements
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --no-dev --group=prod

# Stage 2: Production stage
FROM python:3.15-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

ARG UID=1000
ARG GID=1000

RUN groupadd -g "${GID}" appuser && \
    useradd -m -u "${UID}" -g "${GID}"  appuser&& \
    mkdir -p /app/static_root && \
    chown -R appuser:appuser /app

WORKDIR /app

# Copy the Python dependencies from the builder stage
COPY --from=builder --chown=appuser:appuser /app/.venv /app/.venv

# Copy Django project and startup scripts
COPY --chown=appuser:appuser src/ manage.py compose/entrypoint/ ./

RUN chmod +x \
    /app/entrypoint.sh \
    /app/start.sh \
    /app/start_gunicorn.sh \
    /app/start_tasks_db_worker.sh

# Add dependencies to PATH and Django project to PYTHONPATH
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH="/app" \
    HOME="/home/appuser" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# switch to non-root user
USER appuser

EXPOSE 8000

HEALTHCHECK \
    --interval=5s \
    --timeout=5s \
    --retries=10 \
    --start-period=30s \
    CMD curl -fsS -o /dev/null http://127.0.0.1:8000/ || exit 1

ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["/app/start.sh"]
