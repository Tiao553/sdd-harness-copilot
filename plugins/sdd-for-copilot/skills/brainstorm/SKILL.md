---
name: brainstorm
description: Explore ideas through collaborative dialogue before requirements capture (Phase 0)
---

## Copilot compatibility

Esta skill faz parte do plugin AgentSpec SDD. A raiz do plugin é o diretório dois níveis acima deste `SKILL.md` (de `skills/<nome>/` para a raiz), inclusive quando o plugin estiver instalado no cache do GitHub Copilot CLI (`copilot plugin install`). Recursos do plugin — `kb/`, `rules/`, `rules/specialists/`, `agents/`, `sdd/templates/`, `sdd/architecture/` e `scripts/` — ficam sob essa raiz, e não sob o projeto atual. Referências legadas à pasta de regras (`rules/<categoria>/<agente>.md`) devem ser resolvidas contra `<plugin-root>/rules/specialists/<categoria>/<agente>.md`, e referências à arquitetura SDD contra `<plugin-root>/sdd/architecture/`. A tabela de roteamento é `<plugin-root>/rules/routing.json`; se um recurso referenciado estiver ausente, procure no plugin antes de concluir que ele não está disponível. Leia `.github/kb/` do projeto quando existir e consulte o `kb/` empacotado como material compartilhado de referência; nunca guarde conhecimento do usuário somente no cache do plugin. Leia `COPILOT_WORKFLOW.md` do plugin e respeite `.github/copilot-instructions.md` e `AGENTS.md` do projeto ativo. Nunca invente recursos ausentes nem afirme que um subagente ou hook foi executado sem evidência.

Para um fluxo SDD pedido no projeto atual, antes de usar `.github/sdd/` execute: `python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"`, substituindo os dois placeholders pelos caminhos reais. Isso cria diretórios e templates faltantes sem sobrescrever arquivos existentes. Os caminhos `.github/sdd/features/`, `reports/`, `archive/` e `templates/` nas instruções referem-se ao projeto atual. Inicialize somente quando o usuário pedir SDD. As instruções atuais do usuário prevalecem sobre este fluxo herdado em caso de conflito.


# Brainstorm Command

> Collaborative exploration before requirements capture (Phase 0)

## Usage

```bash
/brainstorm <idea-or-request>
/brainstorm "Build a real-time notification system"
/brainstorm notes/rough-idea.txt
```

## Examples

```bash
# From a direct idea
/brainstorm "I want to automate data quality checks"

# From a file with notes
/brainstorm docs/meeting-notes.md

# From a problem statement
/brainstorm "Our team spends too much time on manual data entry"
```

---

## Overview

This is **Phase 0** of the 5-phase AgentSpec workflow:

```text
Phase 0: /brainstorm → .github/sdd/features/BRAINSTORM_{FEATURE}.md (THIS COMMAND)
Phase 1: /define     → .github/sdd/features/DEFINE_{FEATURE}.md
Phase 2: /design     → .github/sdd/features/DESIGN_{FEATURE}.md
Phase 3: /build      → Code + .github/sdd/reports/BUILD_REPORT_{FEATURE}.md
Phase 4: /ship       → .github/sdd/archive/{FEATURE}/SHIPPED_{DATE}.md
```

The `/brainstorm` command explores ideas through dialogue before capturing formal requirements.

---

## What This Command Does

1. **Explore** - Understand project context and existing patterns
2. **Question** - Ask one question at a time to clarify intent
3. **Collect** - Gather sample files, ground truth, or reference data for LLM grounding
4. **Propose** - Present 2-3 approaches with trade-offs
5. **Simplify** - Apply YAGNI to remove unnecessary features
6. **Validate** - Incrementally confirm understanding
7. **Document** - Generate BRAINSTORM document for /define

---

## Process

### Step 1: Gather Context

```markdown
Read(<plugin-root>/COPILOT_WORKFLOW.md)
Read(.github/sdd/templates/BRAINSTORM_TEMPLATE.md)
Explore project structure, recent commits, existing patterns
```

### Step 2: Discovery Questions

Ask questions ONE AT A TIME:

| Question Type | When to Use |
|---------------|-------------|
| Multiple Choice | When options are clear (preferred) |
| Open-Ended | When exploring unknown territory |
| Clarifying | When answer was vague |

**Minimum:** 3 questions before proposing approaches

### Step 3: Sample Collection (LLM Grounding)

Ask about available samples to improve AI/LLM accuracy:

```markdown
"Do you have any samples that could help ground the solution?
(a) Sample input files
(b) Expected output examples
(c) Ground truth / verified data
(d) None available"
```

If samples exist, analyze and document them in the BRAINSTORM output.

### Step 4: Explore Approaches

Present 2-3 distinct approaches:

```markdown
### Approach A: {Name} ⭐ Recommended
**Why:** {Reasoning}
**Pros:** {Benefits}
**Cons:** {Trade-offs}

### Approach B: {Name}
**Why not recommended:** {Reasoning}
```

### Step 5: Apply YAGNI

For each feature, ask:
- Do we need this for MVP?
- Does this solve the core problem?

Remove features that don't pass. Document what was removed and why.

### Step 6: Validate Incrementally

Present design in sections (200-300 words each):

```text
Section → Check with user → Adjust if needed → Next section
```

**Minimum:** 2 validation checkpoints

### Step 7: Generate Document

```markdown
Write(.github/sdd/features/BRAINSTORM_{FEATURE}.md)
```

---

## Output

| Artifact | Location |
|----------|----------|
| **Brainstorm Document** | `.github/sdd/features/BRAINSTORM_{FEATURE}.md` |

**Next Step:** `/define .github/sdd/features/BRAINSTORM_{FEATURE}.md`

---

## Quality Gate

Before marking complete:

```text
[ ] Minimum 3 discovery questions asked
[ ] Sample collection question asked
[ ] At least 2 approaches explored
[ ] YAGNI applied (features removed)
[ ] Minimum 2 validations completed
[ ] User confirmed selected approach
[ ] Draft requirements included
```

---

## Interaction Style

### One Question at a Time

```markdown
GOOD:
"What's the primary use case?
(a) Internal reporting
(b) Customer-facing
(c) Both"

BAD:
"What's the use case? Who are the users? What's the timeline?"
```

### Lead with Recommendation

```markdown
GOOD:
"I recommend Approach A because [reasoning].
Here are the alternatives to consider..."

BAD:
"Here are three approaches. Which one do you want?"
```

### Be Ready to Go Back

```markdown
GOOD:
"That's different from what I understood. Let me revise..."

BAD:
"Moving on to the next section..."
```

---

## When to Use /brainstorm vs /define

| Scenario | Use |
|----------|-----|
| Vague idea, need to explore | `/brainstorm` |
| Clear requirements, ready to capture | `/define` directly |
| Existing BRAINSTORM document | `/define <brainstorm-file>` |
| Meeting notes with clear asks | `/define` directly |
| "I want to build something but not sure what" | `/brainstorm` |

---

## Tips

1. **Take your time** - Exploration is about understanding, not speed
2. **Ask why** - "Why do you need this?" reveals true requirements
3. **Challenge scope** - Most features aren't needed for MVP
4. **Trust the user** - They know their domain, you know patterns
5. **Document removed features** - They might come back later

---

## Handling Different Inputs

| Input Type | Approach |
|------------|----------|
| Vague idea | Start with "Tell me more about..." |
| Specific request | Validate understanding, then explore approaches |
| Problem statement | Focus on pain points, then solutions |
| Feature request | Question the need, explore alternatives |
| Comparison request | Explore trade-offs, make recommendation |

---

## References

- Agent: `<plugin-root>/rules/specialists/workflow/brainstorm-agent.md`
- Template: `.github/sdd/templates/BRAINSTORM_TEMPLATE.md`
- Contracts: `<plugin-root>/sdd/architecture/WORKFLOW_CONTRACTS.yaml`
- Next Phase: `<plugin-root>/skills/define/SKILL.md`
