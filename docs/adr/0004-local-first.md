# ADR-0004: Local-first espelhando S3

- Status: Accepted
- Date: 2026-12-30
- Deciders: Carlos Eduardo Ramos

## Contexto

O desenho anterior colocava Bronze no S3 e processamento no Fargate desde o MVP de dados. O critério atual é custo baixo ou zero, manutenção simples e execução 100% local primeiro.

## Decisão

O lake roda local. A raiz é só config: `LAKE_ROOT=./lake` hoje, `s3://…` depois. Prefixos e partições espelham o layout S3 (`bronze/webmotors/dt=/run_id=/lane=`, `silver/`, `gold/`, `quality/`). Migrar para AWS deve ser mudança de config, não de código. Fargate, ECR e Terraform ficam para depois dessa migração.

A app lê Gold por arquivo local sincronizado, sem S3 public-read nesta fase.

## Alternativas consideradas

- S3 desde o primeiro Bronze: demonstra cloud cedo, mas adiciona custo e credencial antes do pipeline existir.
- Layout local diferente do S3: forçaria reescrita na migração.

## Consequências

- L0 já resolve `LAKE_ROOT` e cria os prefixos.
- Terraform permanece reservado em `infra/terraform/`.
- Writer Bronze ainda é **Planned**.

## Links

- [processing/lake.py](../../processing/lake.py)
