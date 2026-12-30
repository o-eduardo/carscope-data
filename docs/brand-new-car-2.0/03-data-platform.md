# Plataforma de dados (recorte do antigo 03)

**Status:** L0 parcial. Pipeline medalhão **Planned**.  
**Companheiros:** [04](04-data-architecture.md) · [06](06-architecture-review.md) · [ADRs](../adr/README.md)

Este recorte substitui, neste repositório, as seções de Automotive Data Platform, integração de mercado e custos de DE do antigo `03-technical-architecture.md`. A Application Platform permanece no repo [`carscope`](https://github.com/o-eduardo/carscope).

**Atualização 2026-12-30:** execução 100% local primeiro; Dagster no lugar de Airflow; Iceberg no MVP; Fargate/ECR/Terraform depois da migração AWS.

## Runtime

| Componente | Responsabilidade | Status |
|------------|------------------|--------|
| Docker Compose | Dagster webserver + daemon e operador `:8765` | Implemented (L0) |
| Dagster | Assets, lineage, checks, partições `dt`/`run_id` | Projeto vazio Implemented; assets Planned |
| Python Hunter | Ingest HTTP, UI do operador, contrato v1 | Implemented |
| Lake local | Prefixos S3 em `LAKE_ROOT` | Layout Implemented; writer Bronze Planned |
| Iceberg + catálogo local | Silver e Gold analítico | Planned |
| dbt Core + DuckDB | Staging, intermediate, marts, SCD2, testes | Planned |
| JSON Gold | `opportunities_latest.json` e `_publish.json` | Planned |
| Soda / dbt-expectations / Elementary | Gates e observabilidade | Planned |
| Terraform / Fargate / ECR / S3 | Fase AWS | Planned, depois do local |

Fora de escopo: Spark, Kafka, Snowflake, MWAA, NAT Gateway.

## Integração

```mermaid
sequenceDiagram
  participant DG as Dagster
  participant H as Hunter
  participant BR as LakeBronze
  participant PUB as GoldServing
  participant SPA as SPA
  DG->>H: start hunt
  H->>BR: raw JSON plus _ingest.json
  DG->>PUB: Silver Gold quality publish
  SPA->>PUB: le arquivo sincronizado
  Note over SPA: dados de usuario nunca sao escritos pelo pipeline
```

A app só lê produtos publicados. Até o Gold existir, o import continua em `:8765`.

O pipeline nunca escreve orçamento, garagem ou cenários. Segredos de ingest ficam no `.env` do operador.

## Custo (cenário local)

- Compute: laptop.
- Sem S3, Fargate, NAT ou MWAA nesta fase.
- Compose e Dagster locais: custo de nuvem zero.
- Volume baixo; Spark e Kafka não se justificam.

A migração AWS reabre o cenário on-demand (S3 + jobs), sem voltar a Airflow como default.
