# Stage 1: Base build stage
FROM ghcr.io/astral-sh/uv:python3.15-trixie-slim AS builder

ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=0

WORKDIR /app
 
# Set environment variables to optimize Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1 

# Install requirements
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --no-dev --group=prod

# Stage 2: Production stage
FROM python:3.15-slim
 
RUN useradd -m -r appuser && \
   mkdir -p /app/database && \
   chown -R appuser:appuser /app
 
WORKDIR /app
 
# Copy the Python dependencies from the builder stage
COPY --from=builder --chown=appuser:appuser /app/.venv /app/.venv

# Copy Django project
COPY --chown=appuser:appuser src/ ./
COPY --chown=appuser:appuser manage.py ./

COPY --chown=appuser:appuser compose/entrypoint.sh ./
RUN chmod +x /app/entrypoint.sh
 
# Set environment variables to optimize Python
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONPATH="/app" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
 
# Switch to non-root user
USER appuser
 
EXPOSE 8080
 
ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "3", "changelog.wsgi:application"]
