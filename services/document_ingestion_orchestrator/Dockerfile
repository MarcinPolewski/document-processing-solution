FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

COPY pyproject.toml ./

RUN uv sync 

COPY src ./src

EXPOSE 8080
CMD ["uv", "run", "./src/__main__.py"]