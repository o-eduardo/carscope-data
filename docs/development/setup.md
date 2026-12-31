# Ambiente de desenvolvimento

## Pré-requisitos

- Python 3.11+
- Docker e Docker Compose, para a stack L0
- Git

## Hunter local

```bash
cp .env.example .env
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_car_hunter_report.py --dry-run
```

O catálogo de lanes versionado é sintético. Cookie ou token da Webmotors só entra no `.env` quando um hunt ao vivo for necessário.

Testes:

```bash
cd scripts
python -m unittest webmotors.test_import_contract webmotors.test_rating_soft webmotors.test_search_health webmotors.test_triage_leilao
cd ..
python -m unittest processing.test_lake
```

Operador para a app em `:8765`:

```bash
python scripts/car_hunter_app.py --api-only
```

## Stack L0

```bash
docker compose up --build
```

Sobe Dagster webserver, daemon e o operador FastAPI. Sem nuvem.

## O que ainda não é necessário

Writer Bronze, Iceberg, dbt, Soda, Elementary, replay e Terraform são **Planned**.
