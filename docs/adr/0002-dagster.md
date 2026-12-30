# ADR-0002: Dagster no lugar de Airflow

- Status: Accepted
- Date: 2026-12-30
- Deciders: Carlos Eduardo Ramos

## Contexto

O desenho anterior usava Airflow local + Postgres de metadata. Airflow já faz parte do trabalho cotidiano do autor. O critério do portfólio é praticar tecnologias fora desse dia a dia, com custo baixo e engenharia real.

## Decisão

A orquestração local é **Dagster**, por assets, lineage, asset checks e partições `dt` / `run_id`. No L0 o projeto existe e sobe vazio. Assets Bronze→Gold entram em L1–L4.

## Alternativas consideradas

- Airflow local: conhecido, mas repetiria o stack do trabalho e exigiria Postgres só para metadata.
- Sem orquestrador: insuficiente para lineage, checks e replay demonstráveis.

## Consequências

- Compose sobe webserver e daemon, sem Postgres de Airflow.
- FR-ADP-03 e o roadmap passam a falar em Dagster.
- Implementação dos assets continua **Planned**.

## Links

- [orchestration/README.md](../../orchestration/README.md)
