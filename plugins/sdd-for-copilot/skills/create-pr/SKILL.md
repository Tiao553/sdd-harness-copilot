---
name: create-pr
description: Create pull request with conventional commits and structured descriptions
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Criar pull request no Copilot

Use esta skill quando o usuário solicitar a criação de um pull request. Entenda o trabalho e prepare título, descrição e plano de testes adequados ao repositório. Um pedido de revisão não autoriza criar um PR.

## Procedimento

1. Inspecione instruções e template do repositório, branch atual, upstream, estado Git e diff em relação à base efetiva. Identifique arquivos já modificados pelo usuário e defina o escopo; não use `git add -A` indiscriminadamente.
2. Revise requisitos e evidências em DEFINE, DESIGN, EDD, TDD e BUILD_REPORT quando existirem. Execute verificações apropriadas e registre resultados e limitações reais. Se a revisão foi solicitada, aplique a skill `review` disponível; não invente a execução de revisores ou ferramentas.
3. Prepare um título e uma descrição específicos com problema, mudança e testes realizados. Use convenções e template do repositório. Não inclua coautorias, resultados ou links inventados.
4. Crie uma branch ou commit apenas se necessário e autorizado pelo escopo do pedido. Inclua somente arquivos relacionados. Use GitHub CLI ou integração disponível, detectando a branch-base e sem assumir `main`.
5. Publique o PR ou rascunho conforme solicitado. Preserve alterações não relacionadas e apresente o link e o resultado das verificações. Uma falha de autenticação ou ausência de permissão deve ser informada, sem contorná-la.

Não faça merge nem publique mudanças além do pedido. Uma solicitação explícita de criar PR autoriza as etapas necessárias para criá-lo, respeitadas as instruções do usuário e do ambiente.
