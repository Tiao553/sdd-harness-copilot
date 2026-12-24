---
name: design
description: Create architecture and technical specification (Phase 2)
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Design Command

## SDD no Copilot: EDD e TDD

Além do DESIGN, produza `.github/sdd/features/EDD_{FEATURE_NAME}.md` e
`.github/sdd/features/TDD_{FEATURE_NAME}.md`, usando respectivamente os modelos
`EDD_TEMPLATE.md` e `TDD_TEMPLATE.md` inicializados no projeto. O EDD descreve
implementação, ordem, dependências e verificação de cada etapa. O TDD define
critérios de aceite, cenários positivos e negativos, comandos e evidências;
planeje teste antes da implementação quando fizer sentido. Vincule os três
documentos ao DEFINE e entre si, sem duplicar detalhes desnecessariamente.
Preserve documentos existentes e reconcilie alterações antes de substituí-los.

> Create architecture and technical specification in one pass (Phase 2)

## Usage

```bash
/design <define-file>
```

## Examples

```bash
/design .github/sdd/features/DEFINE_NOTIFICATION_SYSTEM.md
/design DEFINE_USER_AUTH.md
/design .github/sdd/features/DEFINE_SEARCH_API.md
```

---

## Overview

This is **Phase 2** of the 5-phase AgentSpec workflow:

```text
Phase 0: /brainstorm → .github/sdd/features/BRAINSTORM_{FEATURE}.md (optional)
Phase 1: /define     → .github/sdd/features/DEFINE_{FEATURE}.md
Phase 2: /design     → .github/sdd/features/DESIGN_{FEATURE}.md (THIS COMMAND)
Phase 3: /build      → Code + .github/sdd/reports/BUILD_REPORT_{FEATURE}.md
Phase 4: /ship       → .github/sdd/archive/{FEATURE}/SHIPPED_{DATE}.md
```

The `/design` command combines what used to be Plan + Spec + ADRs into a single document with architecture decisions inline.

---

## What This Command Does

1. **Analyze** - Understand requirements from DEFINE
2. **Architect** - Design high-level solution with diagrams
3. **Decide** - Document key decisions with rationale (inline ADRs)
4. **Specify** - Create file manifest and code patterns
5. **Plan Testing** - Define testing strategy

---

## Process

### Step 1: Load Context

```markdown
Read(.github/sdd/features/DEFINE_{FEATURE}.md)
Read(.github/sdd/templates/DESIGN_TEMPLATE.md)
Read(<plugin-root>/COPILOT_WORKFLOW.md)

# Explore codebase for patterns:
Glob(**/*.py) | head -20
Grep("class |def ") | sample
```

### Step 2: Create Architecture

Design the solution:

| Component | Content |
|-----------|---------|
| **Overview** | ASCII diagram of system |
| **Components** | List of modules/services |
| **Data Flow** | How data moves through system |
| **Integration Points** | External dependencies |

### Step 3: Document Decisions (Inline ADRs)

For each significant choice:

```markdown
### Decision: {Name}

| Attribute | Value |
|-----------|-------|
| **Status** | Accepted |
| **Date** | YYYY-MM-DD |

**Context:** Why this decision was needed

**Choice:** What we're doing

**Rationale:** Why this approach

**Alternatives Rejected:**
1. Option A - rejected because X
2. Option B - rejected because Y

**Consequences:**
- Trade-off we accept
- Benefit we gain
```

### Step 4: Create File Manifest

List all files to create/modify:

| # | File | Action | Purpose | Dependencies |
|---|------|--------|---------|--------------|
| 1 | `path/to/file.py` | Create | Main handler | None |
| 2 | `path/to/config.yaml` | Create | Configuration | None |
| 3 | `path/to/handler.py` | Create | Request handler | 1, 2 |

### Step 5: Define Code Patterns

Provide copy-paste ready code snippets for key patterns.

### Step 6: Plan Testing Strategy

| Test Type | Scope | Tools |
|-----------|-------|-------|
| Unit | Functions | pytest |
| Integration | API | pytest + requests |
| E2E | Full flow | Manual/automated |

### Step 7: Save

```markdown
Write(.github/sdd/features/DESIGN_{FEATURE_NAME}.md)
```

---

## Output

| Artifact | Location |
|----------|----------|
| **DESIGN** | `.github/sdd/features/DESIGN_{FEATURE_NAME}.md` |

**Next Step:** `/build .github/sdd/features/DESIGN_{FEATURE_NAME}.md`

---

## Quality Gate

Before saving, verify:

```text
[ ] Architecture diagram is clear
[ ] All major decisions documented with rationale
[ ] File manifest is complete (all files listed)
[ ] Code patterns are copy-paste ready
[ ] Testing strategy covers requirements
[ ] No circular dependencies in architecture
```

---

## Tips

1. **Diagram First** - ASCII art clarifies thinking
2. **Decisions Are Permanent** - Document the "why" not just "what"
3. **Self-Contained Files** - Each file should work independently
4. **Config Over Code** - Use YAML for tunables, not hardcoded values
5. **Test Early** - Design for testability from the start

---

## References

- Agent: `<plugin-root>/rules/specialists/workflow/design-agent.md`
- Template: `.github/sdd/templates/DESIGN_TEMPLATE.md`
- Contracts: `<plugin-root>/sdd/architecture/WORKFLOW_CONTRACTS.yaml`
- Next Phase: `<plugin-root>/skills/build/SKILL.md`
