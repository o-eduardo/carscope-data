# ADR-0003: Iceberg e catálogo local

- Status: Accepted
- Date: 2026-12-30
- Deciders: Carlos Eduardo Ramos

## Contexto

O MVP anterior tratava Iceberg como opcional, só se houvesse writers concorrentes. Snapshots, evolução de schema e time travel são prática de mercado e cabem em custo zero no lake local.

## Decisão

Silver e Gold analítico usam **Apache Iceberg** sobre Parquet. Catálogo local inicial: PyIceberg `SqlCatalog` em SQLite. Leitura via DuckDB (`iceberg`) ou PyIceberg. JSON continua o contrato de consumo da app. S3 + catálogo gerenciado ficam para a migração AWS.

O mecanismo exato de escrita (PyIceberg no Silver; dbt-duckdb + registro no catálogo) será documentado na implementação L2/L3.

## Alternativas consideradas

- Só Parquet em arquivos: mais simples, menos evidência de table format.
- Iceberg só depois do MVP: atrasa a competência que o portfólio quer mostrar.

## Consequências

- Iceberg entra no MVP de dados, não na lista de “avançado”.
- A app nunca lê Iceberg.
- A implementação ainda é **Planned**.

## Links

- [04 — arquitetura de dados](../brand-new-car-2.0/04-data-architecture.md)
