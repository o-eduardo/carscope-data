# ADR-0001: Separação dos repositórios

- Status: Accepted
- Date: 2026-12-30
- Deciders: Carlos Eduardo Ramos

## Contexto

O CarScope nasceu como produto e portfólio de Data Engineering no mesmo repositório. O valor demonstrativo de DE está em ingest, contratos, lake, orquestração, modelagem, qualidade e replay. A aplicação React é outra camada, com prioridade posterior e execução só local.

## Decisão

- Dados ficam no repositório público `o-eduardo/carscope-data`.
- A aplicação permanece em `o-eduardo/carscope`.
- A app só lê produtos publicados da camada de consumo.
- Docs de produto (discovery, PRD, roadmap) ficam na app. Este repo tem README, arquitetura, ADRs e uma cópia do framework de backlog.
- Nenhum import de código cruza os repositórios. A única dependência é o contrato.

## Alternativas consideradas

- Manter o monorepo: mistura runtime da app com a trilha de DE e dilui o portfólio.
- Começar o repo de dados sem histórico: perde a evidência de autoria do Hunter.

## Consequências

- CI, issues e docs passam a ter dono por repo.
- O import `:8765` continua até o Gold existir; a troca para o arquivo sincronizado será explícita.
- O histórico de `scripts/webmotors` foi preservado com `git filter-repo`.

## Links

- [README](../../README.md)
- [Contrato](../car-hunter-import-contract.md)
