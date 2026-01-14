FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

COPY pyproject.toml ./

RUN uv sync 

COPY src ./src

EXPOSE 8000
CMD ["uv", "run", "./src/__main__.py", "--host", "0.0.0.0", "--port", "8000"]
