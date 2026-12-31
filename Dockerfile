FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt requirements-l0.txt ./
COPY scripts/requirements.txt scripts/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONPATH=/app:/app/scripts:/app/orchestration
ENV LAKE_ROOT=/app/lake
ENV DAGSTER_HOME=/app/.dagster
ENV CAR_HUNTER_HOST=0.0.0.0

RUN mkdir -p /app/lake /app/.dagster

EXPOSE 3000 8765
