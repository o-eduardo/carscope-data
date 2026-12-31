# ADR-0006: Rating no Gold

- Status: Accepted
- Date: 2026-12-30
- Deciders: Carlos Eduardo Ramos

## Contexto

Há duas implementações de rating: o engine JS da garagem e o proxy Python do Hunter. Isso gera risco de drift. A app não deve calcular o rating de mercado a partir de duas fontes.

## Decisão

O Gold passa a entregar o rating (fonte única). Até lá, a cópia JS × Python é aceita e fica **sinalizada** nos READMEs dos dois repositórios.

## Alternativas consideradas

- Unificar já no L0: misturaria regra de produto com a fundação do lake.
- Deixar as duas cópias sem aviso: esconde o risco.

## Consequências

- L3/pós-L4 inclui rating no produto `opportunities_latest.json`.
- A app continua dona dos engines de financiamento, TCO e decision score.

## Links

- [README](../../README.md)
- Rating Python: `scripts/webmotors/rating.py`
