# Auditoria da documentação para engenharia de backlog

**Data:** 2026-12-30 (America/Sao_Paulo)  
**Escopo:** inventário do repositório `carscope-data` depois da separação e do L0.  
**Fora de escopo:** GitHub Issues, código de aplicação, redesenho de arquitetura.

Esta auditoria substitui, neste repo, o snapshot do monorepo de 2026-12-29.

---

## 1. Inventário de artefatos

### 1.1 Specs de dados neste repo

| Artefato | Local | Propósito |
|----------|-------|-----------|
| Índice | [`docs/README.md`](../README.md) | Status Implemented / Planned / Proposed |
| Plataforma de dados | [`docs/brand-new-car-2.0/03-data-platform.md`](../brand-new-car-2.0/03-data-platform.md) | Runtime DE, integração, custo local |
| Arquitetura de dados | [`docs/brand-new-car-2.0/04-data-architecture.md`](../brand-new-car-2.0/04-data-architecture.md) | Lake, contratos, qualidade, replay |
| Review | [`docs/brand-new-car-2.0/06-architecture-review.md`](../brand-new-car-2.0/06-architecture-review.md) | Review original + atualização 2026-12-30 |
| Case | [`docs/brand-new-car-2.0/07-portfolio-case.md`](../brand-new-car-2.0/07-portfolio-case.md) | Narrativa de entrevista |
| Overview | [`docs/data-engineering/overview.md`](../data-engineering/overview.md) | Fluxo alvo curto |
| Contrato | [`docs/car-hunter-import-contract.md`](../car-hunter-import-contract.md) | `schemaVersion: 1` |
| ADRs | [`docs/adr/`](../adr/README.md) | Seis decisões aceitas em 2026-12-30 |

### 1.2 Specs de produto (repo da app)

Discovery, PRD, arquitetura da Application Platform e roadmap: [`o-eduardo/carscope`](https://github.com/o-eduardo/carscope).

### 1.3 Código e operação

| Artefato | Local | Status |
|----------|-------|--------|
| Hunter | `scripts/webmotors/` | Implemented |
| Operador `:8765` | `scripts/car_hunter_app.py` | Implemented |
| Lake layout | `processing/lake.py`, `LAKE_ROOT` | Implemented (L0) |
| Dagster | `orchestration/` | Definitions vazias Implemented; assets Planned |
| dbt | `analytics/dbt/` | Planned |
| Fixtures sintéticas | `fixtures/bronze/` | Implemented (L0) |
| Terraform | `infra/terraform/` | Planned, fase AWS |
| CI | `.github/workflows/ci.yml` | Hunter + lake layout |

---

## 2. Fonte da verdade

| Assunto | Fonte |
|---------|--------|
| Lake, Bronze/Silver/Gold, replay | `04` + ADRs deste repo |
| Runtime DE local | `03-data-platform.md` + ADR-0002/0004 |
| Contrato de consume | `car-hunter-import-contract.md`; JSON Schema Planned |
| Produto, FR/BR, jornadas | PRD no repo da app |
| Rating de mercado | ADR-0006: Gold será a fonte única; até lá JS × Python sinalizados |

---

## 3. Decisões travadas nesta fase

- Repos separados; app só lê produtos publicados.
- Local-first; `LAKE_ROOT` espelha S3.
- Dagster, não Airflow.
- Iceberg no MVP de dados.
- Soda + dbt-expectations + Elementary.
- Fixtures sintéticas podem ser commitadas. Nunca cookies, tokens, dumps vivos ou dado de vendedor.
- SAM/DynamoDB da app estão congelados e fora deste repo.

---

## 4. Ainda Planned

L1 Bronze, L2 Silver Iceberg, L3 dbt/Gold/publish, L4 replay e qualidade, rating no Gold, AMI, migração AWS.

Não criar issues até o owner autorizar. Quando autorizar, o primeiro backlog segue L0 residual → L1 → L4, não hosting da SPA.
