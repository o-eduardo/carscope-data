# ADR-0005: Soda, dbt-expectations e Elementary

- Status: Accepted
- Date: 2026-12-30
- Deciders: Carlos Eduardo Ramos

## Contexto

O roadmap citava Great Expectations. O critério é ferramenta simples, local e suficiente para gates de ingest, testes dbt e observabilidade.

## Decisão

- Entrada do Bronze: **Soda Core** (`_ingest.json`, status HTTP, hash, contagens). Falha bloqueia processamento.
- Camadas dbt: testes nativos + **dbt-expectations**.
- Orquestração: asset checks do Dagster, bloqueantes antes do publish.
- Contrato: JSON Schema + fixture.
- Observabilidade: **Elementary** (pacote dbt + report).

O relatório de qualidade é publicado junto com o Gold.

## Alternativas consideradas

- Great Expectations: mais pesado para o volume e o recorte local.
- Só testes dbt: não cobre o contrato de `_ingest.json` na entrada.

## Consequências

- A implementação é **Planned** (L1 e L4).
- CI de replay de fixture entra quando o writer Bronze existir.

## Links

- [04 § qualidade](../brand-new-car-2.0/04-data-architecture.md)
