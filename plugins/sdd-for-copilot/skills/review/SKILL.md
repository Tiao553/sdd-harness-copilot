---
name: review
description: Review code changes against requirements and tests, with optional existing review tools.
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Revisão de código no Copilot

Use esta skill para revisar alterações, priorizando defeitos verificáveis, regressões e lacunas de testes. O usuário define o escopo; se não definir, inspecione o estado Git e escolha uma base apropriada, explicitando-a.

## Procedimento

1. Leia as instruções do projeto e, quando houver, DEFINE, DESIGN, EDD, TDD e BUILD_REPORT relevantes. Confira branch, arquivos e diff, incluindo alterações não commitadas quando estiverem no escopo.
2. Analise correção, compatibilidade, segurança, tratamento de falhas, requisitos e testes. Verifique o fluxo e busque evidências para cada achado.
3. Quando fizer sentido e estiver disponível, execute ferramentas existentes do projeto. CodeRabbit é opcional: somente use se instalado, configurado e pertinente; não suponha que foi executado e respeite suas implicações de acesso ao código.
4. Apresente primeiro os problemas acionáveis, em ordem de gravidade, com arquivo, linha, causa, impacto e cenário de reprodução. Relacione os testes executados e as limitações. Se não encontrar problemas, diga isso e registre riscos residuais.

A revisão é somente leitura por padrão. Não faça commit, push, crie PR ou altere arquivos sem que isso faça parte do pedido. Não atribua achados a um modelo, ferramenta ou revisor que não participou.
