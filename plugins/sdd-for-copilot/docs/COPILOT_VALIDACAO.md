# Estado da adaptação para GitHub Copilot

Origem: adaptação do projeto AgentSpec (luanmorenommaciel/agentspec) para o
GitHub Copilot CLI, com o nome `sdd-for-copilot`, versão `3.1.1-copilot.1`.
A cópia mantém a licença MIT. O histórico das versões anteriores está em
[CHANGELOG.md](../CHANGELOG.md).

## Componentes

| Componente | Adaptação | Evidência / situação |
|:--|:--|:--|
| Manifesto | `plugin.json` sem `$schema`, referenciando `agents/`, `skills/`, `hooks.json` e `.mcp.json`. | Teste automatizado: JSON válido e recursos referenciados existentes. |
| Skills | Catálogo de 10 skills: `brainstorm`, `define`, `design`, `build`, `validate`, `review`, `create-pr`, `iterate`, `ship` e `create-kb`. As skills desativadas não foram portadas. | Teste automatizado: conjunto exato de 10 skills e frontmatter com `name` igual à pasta. Execução fim a fim: pendente. |
| Crews | Cinco crews e o auditor de segurança em `agents/*.agent.md`. | Presença dos arquivos verificada pelo teste de manifesto. Execução real pelo host: pendente. |
| Especialistas | 69 arquivos em `rules/specialists/`, em 9 categorias, roteados por `rules/routing.json`. | Contagem conferida por inspeção de arquivos. Roteamento automático: não comprovado. |
| Base de conhecimento | 26 domínios em `kb/`, mais `kb/_templates/`. | Contagem conferida por inspeção de diretórios. |
| Inicialização | `scripts/copilot_sdd_init.py` cria `.github/sdd/{features,reports,archive,templates}` e copia modelos apenas quando ausentes. | Teste automatizado: layout criado, execução repetida sem alteração e conteúdo existente preservado. |
| Hook de segurança | `hooks.json` (`preToolUse`) chama `scripts/copilot_security_hook.py`, que lê `toolArgs` e reutiliza os padrões do AgentSpec. | Testes automatizados: comando destrutivo negado, comando inofensivo liberado e payload malformado sem falha. Bloqueio pelo host: pendente. |
| Hook de sessão | `hooks.json` (`sessionStart`) chama `scripts/session_start_hook.py`. | Caminho do script verificado pelo teste de manifesto. Execução pelo host: pendente. |
| MCP | `.mcp.json` com `context7` e `seq-think` via `npx`. | Teste automatizado: JSON válido e os dois servidores declarados. Conexão pelo plugin: pendente; exige Node.js, `npx` e rede. Versões não fixadas. |
| Instalação | `copilot plugin install` a partir do repositório ou de um clone local; `scripts/install_local_plugin.ps1 -VerifyLive` no Windows. | Instalação real e `copilot plugin list`: pendente. |
| Documentação | `README.md`, `COPILOT_WORKFLOW.md` e `AGENTS.md`, com estrutura `.github/sdd/`. | Revisão de conteúdo. Varredura automatizada de termos de outras plataformas. |

## Testes automatizados

Os testes ficam em `tests/test_copilot_plugin.py`. Para executá-los a partir da
pasta do plugin:

```bash
python -m unittest discover -s tests -v
```

Cobertura:

- inicialização idempotente e sem sobrescrita de arquivos;
- catálogo de 10 skills com frontmatter válido;
- guarda de segurança: negação, liberação e payload malformado;
- manifestos JSON, referências existentes e scripts de hook presentes;
- varredura de termos de outras plataformas fora de `kb/`, `tests/` e do histórico do `CHANGELOG.md`.

Os testes não substituem a execução no Copilot CLI. Eles verificam arquivos e
contratos dos scripts, não o comportamento do host.

## Limitações e divergências conhecidas

- **Contagem de domínios:** a KB tem 26 domínios. A pasta `kb/_templates/` é
  material de modelo e não é contada como domínio.
- **Variáveis de ambiente do /validate:** `skills/validate/scripts/llm.py` lê
  `OPENAI_API_KEY`, `OPENAI_API_BASE` e `CREWAI_MODEL`. Os nomes foram mantidos
  no `.env.example` porque é com eles que o código funciona. O uso dessas
  variáveis é opcional e não é exigido pelo fluxo com o Copilot CLI.
- **Hooks:** os padrões bloqueados são os do AgentSpec original. O hook não é
  uma barreira de segurança completa e depende de o Copilot CLI executá-lo.
- **Especialistas:** são arquivos de referência. Não há evidência de que sejam
  registrados como subagentes nativos.

## Ainda não verificado

Os itens abaixo não devem ser considerados concluídos até haver evidência de
execução:

1. Instalação real com `copilot plugin install` e aparição em `copilot plugin list`.
2. Execução do `scripts/install_local_plugin.ps1 -VerifyLive` no Windows.
3. Disparo das skills pelo Copilot CLI, do início ao fim, em um projeto temporário.
4. Execução do hook `preToolUse` pelo host, incluindo um comando negado.
5. Conexão dos servidores `context7` e `seq-think` a partir do plugin.
6. Execução das crews de `/validate` e geração do VALIDATION_REPORT.
7. Fluxo completo `build` → `validate` → `ship` em um projeto de exemplo.
8. Atualização e remoção do plugin pelo gerenciamento de plugins do Copilot CLI.
