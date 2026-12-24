---
name: validate
description: Validate an implementation against SDD requirements and the TDD using real test evidence.
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Validação SDD no Copilot

Use para verificar uma implementação em relação a DEFINE, DESIGN, EDD e TDD e produzir evidências de validação. Não confunda uma revisão textual com uma execução automática ou uma aprovação de produção.

## Processo

1. Identifique o projeto e a funcionalidade. Leia os documentos SDD existentes, BUILD_REPORT, diff e arquivos afetados. Se EDD ou TDD estiverem ausentes em um projeto anterior, registre essa limitação e use os critérios disponíveis; não invente documentos ou resultados.
2. Percorra a matriz do TDD e relacione cada requisito aos testes, comandos e evidências. Execute as verificações apropriadas ao escopo e ao ambiente, inclusive cenários de erro quando relevantes. Registre testes não executados e motivos.
3. Avalie aderência aos requisitos, arquitetura, qualidade de código, segurança e prontidão operacional quando pertinente. Apresente achados reproduzíveis com localização, impacto, gravidade e proposta de correção.
4. Produza `.github/sdd/reports/VALIDATION_REPORT_{FEATURE_NAME}.md` com escopo, requisitos e evidências, resultados, falhas, pendências e conclusão. Não declare aprovado se houver critérios bloqueadores falhos ou não comprovados. Preserve relatórios existentes; atualize-os de maneira consciente, sem apagar informações do usuário.

## Motor opcional herdado

O plugin preserva `skills/validate/scripts/` e suas equipes originais. A execução via Python é opcional e requer dependências e configuração compatíveis; use o caminho do script dentro do plugin instalado e o diretório atual do projeto. O `--help` do script define as opções existentes: a opção `--mock` descrita anteriormente não está implementada. Não afirme que as equipes executaram ou que houve pontuação automática sem comprovação. O resultado nativo do GitHub Copilot não inventa uma pontuação numérica.
