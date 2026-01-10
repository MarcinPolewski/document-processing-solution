FROM ubuntu:24.04

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

RUN apt-get update && apt-get install -y \
    python3.12 \
    python3-pip 
    
WORKDIR /app

COPY pyproject.toml ./

RUN uv sync 

COPY src ./src

EXPOSE 8080
CMD ["uv", "run", "./src/__main__.py"]