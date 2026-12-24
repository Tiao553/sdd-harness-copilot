---
name: iterate
description: Update any phase document when requirements or design change (Cross-Phase)
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Iterate Command

## EDD e TDD no Copilot

Além de BRAINSTORM, DEFINE e DESIGN, aplique este processo a `EDD_*.md` e
`TDD_*.md`. Verifique o impacto entre requisitos, design, execução, testes e
implementação; atualize os artefatos relacionados conforme o pedido do usuário,
preservando decisões e evidências existentes.

> Update any phase document when requirements or design changes (Cross-Phase)

## Usage

```bash
/iterate <file> "<change-description>"
```

## Examples

```bash
/iterate BRAINSTORM_SEARCH_API.md "Consider ElasticSearch instead of PostgreSQL full-text search"
/iterate DEFINE_SEARCH_API.md "Add support for fuzzy matching, not just exact search"
/iterate DESIGN_SEARCH_API.md "Services need to be self-contained, no shared common/"
/iterate .github/sdd/features/DEFINE_AUTH.md "Change from JWT to session-based auth"
```

---

## Overview

The `/iterate` command works with **document phases** of the AgentSpec workflow:

```text
Phase 0: /brainstorm → BRAINSTORM_{FEATURE}.md ← /iterate can update
Phase 1: /define     → DEFINE_{FEATURE}.md     ← /iterate can update
Phase 2: /design     → DESIGN_{FEATURE}.md     ← /iterate can update
Phase 3: /build      → (code)                  ← Update DESIGN, then /build
Phase 4: /ship       → (archive)               ← N/A
```

Use `/iterate` when you discover something that needs to change mid-stream.

**Important:** To change code during Phase 3, update the DESIGN document first. The cascade to code triggers a rebuild via `/build`. This ensures traceability.

---

## What This Command Does

1. **Detect Phase** - Identify which phase document is being updated
2. **Analyze Impact** - Determine downstream effects
3. **Update Document** - Apply changes with version tracking
4. **Cascade** - Propagate changes to downstream documents if needed

---

## Process

### Step 1: Load Target Document

```markdown
Read(<target-file>)

# Identify document type:
# - BRAINSTORM_*.md → Phase 0
# - DEFINE_*.md → Phase 1
# - DESIGN_*.md → Phase 2
```

### Step 2: Analyze Change

Determine the change type:

| Change Type | Example | Impact |
|-------------|---------|--------|
| **Additive** | "Also support PDF" | Low - adds to existing |
| **Modifying** | "Change from X to Y" | Medium - updates existing |
| **Removing** | "Remove feature Z" | Medium - simplifies |
| **Architectural** | "Use different pattern" | High - may require redesign |

### Step 3: Apply Changes

Update the document with:

1. **Change Applied** - The actual modification
2. **Version Bump** - Increment version in revision history
3. **Change Note** - What changed and why

### Step 4: Assess Cascade Need

| Source | Cascades To |
|--------|-------------|
| DEFINE change | May need DESIGN update |
| DESIGN change | May need code update |

Determine if downstream documents need updates based on cascade rules.

### Step 5: Execute Cascade (if needed)

If cascade needed, prompt user:

```markdown
"This DEFINE change affects the DESIGN. Options:
(a) Update DESIGN automatically to match
(b) Just update DEFINE, I'll handle DESIGN manually
(c) Show me what would change first"
```

### Step 6: Save Updates

```markdown
Write(<target-file>)
# If cascade:
Write(<downstream-document>)
```

---

## Output

| Artifact | Location |
|----------|----------|
| **Updated Document** | Same location as input |
| **Cascade Updates** | Downstream documents (if applicable) |

---

## Cascade Rules

### DEFINE Changes → DESIGN Impact

| DEFINE Change | DESIGN Impact |
|---------------|---------------|
| New requirement | May need new component |
| Changed success criteria | May need different approach |
| Scope expansion | Needs new sections |
| Scope reduction | Can simplify |
| New constraint | Must be accommodated |

### DESIGN Changes → Code Impact

| DESIGN Change | Code Impact |
|---------------|-------------|
| New file in manifest | Create file |
| Removed file | Delete file |
| Changed pattern | Update affected files |
| New decision | May need refactor |
| Architecture change | Significant updates needed |

---

## Version Tracking

Each document maintains revision history:

```markdown
## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-01-25 | define-agent | Initial version |
| 1.1 | 2026-01-25 | iterate-agent | Added PDF support per user request |
```

---

## Tips

1. **Iterate Early** - Catch changes before coding starts
2. **Be Specific** - "Add X" is better than "make it better"
3. **Check Cascade** - Changes ripple downstream
4. **Keep History** - Version tracking shows evolution
5. **Don't Fight It** - Requirements change, that's normal

---

## When to Use /iterate vs Starting Over

| Situation | Action |
|-----------|--------|
| < 30% change | `/iterate` |
| Add/modify features | `/iterate` |
| Change constraints | `/iterate` |
| > 50% different | New `/define` |
| Different problem entirely | New `/define` |
| Different target users | New `/define` |

---

## References

- Agent: `<plugin-root>/rules/specialists/workflow/iterate-agent.md`
- Contracts: `<plugin-root>/sdd/architecture/WORKFLOW_CONTRACTS.yaml`
