FROM python:3.13-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock* ./

RUN uv sync --no-dev

COPY src/ .

CMD ["uv", "run", "main.py"]