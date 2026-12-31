# Processamento

**Status:** L0 parcial.

Este diretório guarda transforms Python, checks de qualidade e jobs de publicação Gold.

**Implemented agora:** resolução de `LAKE_ROOT` e criação dos prefixos locais que espelham o layout S3 (`processing/lake.py`).

**Planned:** writer Bronze, Silver Iceberg, rejects, `_process.json`, publish Gold e replay.

O Hunter continua em `scripts/`. dbt não chama a Webmotors. A SPA nunca abre DuckDB.
