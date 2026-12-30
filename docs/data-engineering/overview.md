# Overview da arquitetura de Data Engineering

**Status:** L0 no ar; pipeline medalhão ainda **Planned**.

## Fluxo alvo

1. O Hunter Python local grava Bronze JSON imutável. Store atual: lake local em `LAKE_ROOT`, prefixos iguais aos do S3.
2. Dagster orquestra ingest e jobs downstream. **L0:** projeto vazio. Assets **Planned**.
3. Processamento monta Silver e Gold com Python, dbt e DuckDB. Silver/Gold analítico em Iceberg. **Planned.**
4. A SPA lê o último JSON Gold publicado, via sync local. **Planned.**
5. Qualquer lote Bronze completo pode ser reprocessado sem chamar a Webmotors. **Planned.**

```mermaid
flowchart LR
  SRC[HTTP nao oficial] --> H[Hunter local]
  H --> B[Bronze JSON]
  B --> S[Silver Iceberg]
  S --> G[Gold snapshots]
  G --> SPA[SPA React]
  B -.->|replay sem a fonte| S
```

## Runtime atual

O Hunter grava reports datados em `results/` (gitignorado). Isso ainda não é arquivo Bronze. O import da app continua em `:8765` até o Gold existir.

`docker compose up` sobe Dagster (definitions vazias) e o operador. `LAKE_ROOT` default é `./lake`.

## Restrições

- Só o Hunter escreve Bronze.
- dbt nunca chama a Webmotors.
- A SPA nunca abre DuckDB.
- Jobs de processamento não recebem cookies de ingest.
- Gate de qualidade falho mantém o snapshot Gold anterior.

Ver [03 — plataforma de dados](../brand-new-car-2.0/03-data-platform.md) e [04](../brand-new-car-2.0/04-data-architecture.md).
