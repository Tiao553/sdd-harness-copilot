# Changelog

All notable changes to the AgentSpec framework are documented in this file.

## [3.1.1-copilot.1] - 2026-12-24

Porte do `sdd-for-codex` para o GitHub Copilot CLI, com o nome `sdd-for-copilot`.

### Added
- **Manifesto e hooks do Copilot:** `plugin.json` sem `$schema`, `hooks.json` com `preToolUse` (guarda de segurança) e `sessionStart`, e `.mcp.json` com `context7` e `seq-think`.
- **Crews como agentes do Copilot:** as cinco crews de validação e o auditor de segurança em `agents/*.agent.md`.
- **Inicializador de projeto:** `scripts/copilot_sdd_init.py` cria `.github/sdd/{features,reports,archive,templates}` sem sobrescrever arquivos existentes.
- **Guarda de segurança para o Copilot:** `scripts/copilot_security_hook.py` lê o payload `toolName`/`toolArgs` e reutiliza os padrões de bloqueio do AgentSpec.
- **Instalador local:** `scripts/install_local_plugin.ps1` com a opção `-VerifyLive`.
- **Testes do plugin:** `tests/test_copilot_plugin.py` cobre inicialização, catálogo de skills, guarda de segurança, manifestos e varredura de termos de outras plataformas.
- **Documentação:** `README.md` e `COPILOT_WORKFLOW.md` em português, `AGENTS.md` com o inventário atual e `docs/COPILOT_VALIDACAO.md` com o estado da verificação.

### Changed
- Fluxo de documentos movido de `.agents/sdd/` para `.github/sdd/`.
- Documentação, políticas e pastas de referência reescritas para o GitHub Copilot.

### Not ported
- Manifesto legado (`plugin.antigravity.json`, `mcp_config.json`, `mcp.json`) e o `GEMINI.md` herdado.
- 28 skills desativadas (`extras/skills-desativadas/`) não foram incluídas no catálogo.
- Integração com marketplace e recursos de plataforma específicos de outras ferramentas.

### Notes
- Os padrões de bloqueio são os do AgentSpec original. Eles não substituem a revisão humana de comandos e de código gerado.
- Itens ainda sem evidência de execução real no host estão listados em `docs/COPILOT_VALIDACAO.md`.

## [3.1.1] - 2026-12-21

### Added
- **Windows Global Plugin Installer (`scripts/install_local_plugin.ps1`):** Added an idempotent PowerShell script that validates the source repo, safely unlinks any Windows Junction/ReparsePoint without touching the repository, copies a clean allowlist into `%USERPROFILE%\.gemini\config\plugins\agentspec-de`, re-validates the installed copy, and optionally verifies live `GetAllPlugins` RPC discovery.
- **CI Plugin Validation:** Added `python scripts/validate_plugin_manifest.py` to `.github/workflows/ci.yml`.
- **Manifest Count Verification:** Extended `scripts/validate_plugin_manifest.py` to verify `plugin.json` description counts match `rules/routing.json`, `kb/`, and `skills/`, and that `scripts/install_local_plugin.ps1` is present.

### Fixed
- **Auto-Enablement (`mcp_config.json`):** Renamed `sequential-thinking` to `seq-think` and removed `github` (plus `variables` and unsupported `description` fields) so the plugin starts enabled globally without blocking on secret prompts.
- **Hook Protojson Compliance (`scripts/security_pre_hook.py`, `scripts/session_start_hook.py`):** Updated both hooks to parse stdin JSON safely and emit strict protojson output (`{"decision": "allow"|"deny", ...}` and `{}`).
- **Portable Global Path (`rules/AGENTS.md`):** Added proactive routing and global `<PLUGIN_ROOT>` resolution using `%USERPROFILE%\.gemini\config\plugins\agentspec-de` instead of a hardcoded user path, and synced the exact 63-specialist roster across all 9 categories.
- **Documentation & Manifest Counts (`plugin.json`, `README.md`, `GEMINI.md`):** Aligned counts to 63 routed specialists (5 native subagents), 38 skills, 26 KB domains, 2 MCP servers, and 2 lifecycle hooks; fixed broken links; documented why Windows Junctions/symlinks must not be used for global Antigravity plugins; and updated the project structure tree to the native v3.1.x plugin layout.

## [3.1.0] - 2026-11-21

### Added
- **Official Antigravity Plugin Support:** Added `plugin.json` (schema v1), `mcp_config.json`, `hooks.json`, and `assets/logo.svg`.
- **First-Class Skills (`skills/`):** Migrated 34 legacy workflows into 38 native skills with slash command integration (`/pipeline`, `/define`, `/brainstorm`, `/validate`, `/sdd-init`, etc.).
- **Subagents (`agents/`):** Added 5 native subagents (`security-auditor`, `spec-crew`, `code-crew`, `delivery-crew`, `council-crew`) for parallel task delegation and security auditing.
- **SDD Workspace Initializer:** Added `/sdd-init` skill to scaffold `.agents/sdd/` in external user projects.
- **Automated Validation Suite:** Added `scripts/validate_plugin_manifest.py` verifying manifest compliance, skills frontmatter, specialist routing, and rule sizes.

### Changed
- **Router & JIT Specialist Layout:** Moved specialist agents to `rules/specialists/` with consolidated `rules/AGENTS.md` and updated `rules/routing.json`.
- **Global KB & SDD Migration:** Embedded 26 knowledge base domains in `kb/` and templates in `sdd/` at the root of the plugin.

### Removed
- Deprecated `.agents/workflows/` and `.agents/skills/` directories in compliance with modern Antigravity customization standards.
