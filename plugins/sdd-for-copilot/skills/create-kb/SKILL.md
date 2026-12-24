---
name: create-kb
description: Create a complete KB domain from scratch with MCP validation
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Criar ou auditar uma base de conhecimento

Use esta skill para criar ou atualizar documentação de domínio ou auditar uma KB existente. A KB distribuída dentro do plugin é material de referência: trate-a como somente leitura. Por padrão, grave conteúdo novo de forma persistente em `.github/kb/` do projeto ativo; se o usuário especificar outro local persistente, use-o. Nunca grave uma KB do usuário somente no cache do plugin.

## Processo

1. Identifique o domínio e o escopo. Leia primeiro a KB do projeto, se existir, e consulte `kb/_templates/` e `kb/_index.yaml` do plugin como referências. Preserve arquivos e registros existentes.
2. Pesquise fontes adequadas e verificáveis quando o conteúdo exigir informação externa. Use Context7 ou outros recursos apenas se estiverem disponíveis; registre as fontes realmente consultadas e as limitações. Não invente validações ou pontuações.
3. Crie ou atualize os arquivos em `.github/kb/{dominio}/`, com índice e referências necessárias. Mantenha o registro do próprio projeto em `.github/kb/_index.yaml`; preserve entradas existentes e não modifique o índice do plugin instalado.
4. Verifique navegação, caminhos e fontes. No modo de auditoria, relate achados antes de alterar conteúdo, salvo se o usuário também tiver solicitado correções.

A regra `rules/specialists/architect/kb-architect.md` pode orientar o trabalho, sujeita a estas regras de persistência e às instruções atuais do usuário.
