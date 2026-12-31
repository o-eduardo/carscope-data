# Orquestração

**Status:** L0 — projeto Dagster vazio.

O code location `carscope_data` carrega `Definitions` sem assets Bronze→Gold. A UI local sobe em `http://127.0.0.1:3000` via Compose.

**Planned (L1–L4):** assets de ingest, Silver, dbt, publish, asset checks e replay por `run_id`.

Airflow não faz parte deste repositório. A decisão está em [`docs/adr/0002-dagster.md`](../docs/adr/0002-dagster.md).
