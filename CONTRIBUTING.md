# Contribuindo com o CarScope Data

## Fluxo

1. Crie branch a partir de `main`.
2. Use nome focado: `feat/`, `fix/`, `docs/`, `chore/` ou `ci/`.
3. Use [Conventional Commits](https://www.conventionalcommits.org/).
4. Abra pull request.
5. Não faça push direto em `main` depois da fundação.

Issues deste repositório seguem o [framework de backlog](docs/backlog/README.md): título e corpo em pt-BR, DoR antes de desenvolver, DoD para aceitar.

## Checagens locais

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd scripts
python -m unittest webmotors.test_import_contract webmotors.test_rating_soft webmotors.test_search_health webmotors.test_triage_leilao
cd ..
python -m unittest processing.test_lake
```

## Segurança e dados

- Nunca faça commit de `.env`, cookies, JWTs, chaves ou credenciais de nuvem.
- Nunca faça commit de reports de hunt, capturas brutas, fotos de anúncio ou contato de vendedor.
- Fixtures versionadas são sintéticas.
- Lanes pessoais ficam em arquivo local fora do Git.

## Documentação

- Escreva docs em pt-BR. Código, paths, comandos, IDs e jargão de stack permanecem em inglês.
- Marque capacidades como **Implemented**, **Planned** ou **Proposed**.
- Não descreva Bronze, Iceberg, dbt, Gold ou replay como se já rodassem.

## Decisões de arquitetura

Registre ADRs em `docs/adr/`.
