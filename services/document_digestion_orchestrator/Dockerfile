FROM ubuntu:24.04

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

RUN apt-get update && apt-get install -y \
    python3.12 \
    python3-pip 

# Install system dependencies required for OpenCV and docling
RUN apt-get update && apt-get install -y \
    libgl1-mesa-dev \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    ffmpeg \
    libsm6 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml ./

RUN uv sync 

COPY src ./src

EXPOSE 8080
CMD ["uv", "run", "./src/__main__.py"]