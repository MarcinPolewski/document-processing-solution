FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

COPY pyproject.toml ./

RUN uv sync 

COPY src ./src

# # Set environment variables
# ENV PATH="/app/.venv/bin:$PATH"
# ENV PYTHONPATH=/app


# Run the application
# CMD ["python", "-m", "src"]
CMD ["uv", "run", "./src/__main__.py"]