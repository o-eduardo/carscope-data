# CarScope Data

Plataforma de dados do CarScope: ingest local, lake, orquestração e produtos Gold para a aplicação.

A aplicação (SPA, engines JS, API SAM opcional) vive em [`o-eduardo/carscope`](https://github.com/o-eduardo/carscope). Este repositório é dono do Hunter, do lake e do contrato publicado. A app só consome produtos da camada de consumo.

Documentação de produto (discovery, PRD, roadmap) permanece no repo da app. Este repo tem README, arquitetura e ADRs próprios, com links para aqueles documentos.

## O que funciona hoje

- Car Hunter local contra endpoints HTTP não oficiais da Webmotors
- UI do operador FastAPI em `:8765` e contrato de import `schemaVersion: 1`
- Testes unitários do Hunter
- Fundação L0: `LAKE_ROOT` configurável, layout local espelhando prefixos S3, fixtures Bronze sintéticas, projeto Dagster vazio, Docker Compose da stack L0

## O que está planejado

Estas capacidades **não** estão implementadas ainda:

- Writer Bronze + `_ingest.json` (L1)
- Silver em Iceberg + rejects (L2)
- dbt Core + DuckDB, snapshot SCD2, publish `opportunities_latest.json` (L3)
- Replay, Soda, Elementary, SLOs e relatório de qualidade (L4)
- Rating no Gold, AMI, migração S3/AWS

## Rating

Até o Gold entregar o rating como fonte única, existem duas cópias: o engine JS na app e o proxy Python em `scripts/webmotors/rating.py`. A letra deve alinhar; o score pode divergir. Isso está sinalizado de propósito.

## Início rápido

```bash
cp .env.example .env
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/run_car_hunter_report.py --dry-run
```

Stack L0 com um comando (requer Docker):

```bash
docker compose up --build
```

- Dagster: http://127.0.0.1:3000
- Operador Hunter: http://127.0.0.1:8765

A raiz do lake é só config: `LAKE_ROOT=./lake` hoje; `s3://…` depois, sem mudar o layout de prefixos.

## Fronteira com a app

A app lê só produtos publicados. Não lê Bronze, Silver, Iceberg, Parquet nem DuckDB, e não deve chamar a Webmotors. Até o Gold existir, o import da garagem continua em `GET /api/import-bundle` na porta `8765`.

## Aviso sobre a fonte de dados

O Car Hunter usa endpoints não oficiais da Webmotors para pesquisa local. Este projeto não é afiliado à Webmotors. Não faça commit de cookies, tokens, dumps brutos de anúncios ou dados de contato de vendedores.

Preço anunciado não é preço de venda. Anúncio ausente não prova que o veículo foi vendido.

## Contribuição

Veja [CONTRIBUTING.md](CONTRIBUTING.md) e o [framework de backlog](docs/backlog/README.md).

## Licença

[MIT](LICENSE)
