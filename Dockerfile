FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir -U pip uv

COPY pyproject.toml uv.lock /app/
RUN uv sync --frozen --no-dev

COPY src /app/src
COPY tests /app/tests

ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "app.main:app", "--host=0.0.0.0", "--port=8000"]