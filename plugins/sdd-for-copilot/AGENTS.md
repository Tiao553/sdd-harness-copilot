# AgentSpec Agents (GitHub Copilot)

O sdd-for-copilot organiza o trabalho em **5 crews de validação**, **69 especialistas de referência** em **9 categorias**, **10 skills**, **26 domínios de KB** e **2 servidores MCP**. Cada especialista segue um framework cognitivo comum com resolução KB-first, confiança calculada a partir de evidências e condições de parada explícitas.

`5 crews | 69 especialistas | 9 categorias | 10 skills | 26 domínios de KB | 2 MCP`

---

## Arquitetura em camadas

### Camada 1: GitHub Copilot Orchestrator

O orquestrador é o próprio GitHub Copilot CLI. Ele lê as descrições das skills e dos agentes instalados, associa a mensagem do usuário à capacidade mais adequada e invoca a skill ou a crew correspondente.

- Mantém o contexto da conversa e o plano da tarefa
- Escolhe skills e crews com base em nomes, descrições e pedidos explícitos
- É um generalista: sabe **quem** deve executar, não **como** executar o trabalho especializado

### Camada 2: Skills e crews

- **Skills** (`skills/*/SKILL.md`) conduzem cada fase do fluxo SDD e a criação de KB.
- **Crews** (`agents/*.agent.md`) são agentes nativos do Copilot CLI usados na fase de validação e na auditoria de segurança.
- Os contratos de fase ficam em `sdd/architecture/WORKFLOW_CONTRACTS.yaml`.

### Camada 3: Especialistas (referência)

Cada especialista em `rules/specialists/{categoria}/{nome}.md` acrescenta conhecimento de domínio, capacidades, portões de qualidade e anti-padrões. Os arquivos são lidos sob demanda pelas skills e crews; a roteação automática usa `rules/routing.json`.

### Fluxo de uma requisição

```text
Usuário
  │
  ▼
GitHub Copilot Orchestrator
  │── lê descrições de skills, crews e especialistas
  │── escolhe a skill, a crew ou o especialista adequado
  ▼
Execução
  │── KB-first: lê o index.md do domínio (apenas títulos)
  │── carrega um concept ou pattern específico, nunca o domínio inteiro
  │── calcula a confiança pela matriz de concordância
  │── executa se a confiança atingir o limiar; caso contrário, para ou pergunta
  ▼
Resposta com proveniência
  │── confiança declarada
  │── fontes citadas (arquivo da KB, consulta de ferramenta, caminho do código)
```

---

## Crews de validação (`agents/`)

| Crew | Arquivo | Papel |
|---|---|---|
| SpecCrew | `agents/spec-crew.agent.md` | Avalia a implementação contra DEFINE, histórias e critérios de aceite. Pontuação de conformidade funcional (0–100). |
| CodeCrew | `agents/code-crew.agent.md` | Avalia arquitetura, análise estática, tipagem, SQL, qualidade de dados e testes. Pontuação de qualidade técnica (0–100). |
| DeliveryCrew | `agents/delivery-crew.agent.md` | Compara planejado e entregue; avalia observabilidade, rollback, backfill e runbooks. Pontuação de prontidão operacional (0–100). |
| CouncilCrew | `agents/council-crew.agent.md` | Consolida as pontuações e emite o veredito PASS, CONDITIONAL ou BLOCKED com o VALIDATION_REPORT. |
| Security Auditor | `agents/security-auditor.agent.md` | Intercepta comandos destrutivos, procura segredos embutidos e verifica políticas de IAM. |

A ordem de execução da validação é: SpecCrew e CodeCrew em paralelo, depois DeliveryCrew, depois CouncilCrew. O relatório final fica em `.github/sdd/reports/`.

---

## Especialistas por categoria (`rules/specialists/`)

| Categoria | Qtd. | Exemplos |
|---|---:|---|
| architect | 9 | `pipeline-architect`, `schema-designer`, `medallion-architect`, `lakehouse-architect`, `migration-architect`, `genai-architect`, `kb-architect`, `data-platform-engineer`, `the-planner` |
| cloud | 11 | `aws-data-architect`, `aws-lambda-architect`, `aws-deployer`, `lambda-builder`, `gcp-data-architect`, `ai-data-engineer-gcp`, `ai-data-engineer-cloud`, `ai-prompt-specialist-gcp`, `ci-cd-specialist`, `github-actions-specialist`, `supabase-specialist` |
| data-engineering | 15 | `dbt-specialist`, `spark-engineer`, `spark-specialist`, `spark-performance-analyzer`, `spark-troubleshooter`, `spark-streaming-architect`, `airflow-specialist`, `streaming-engineer`, `sql-optimizer`, `lakeflow-architect`, `lakeflow-expert`, `lakeflow-pipeline-builder`, `lakeflow-specialist`, `ai-data-engineer`, `qdrant-specialist` |
| data-viz | 5 | `chart-architect`, `dashboard-designer`, `power-bi-developer`, `storytelling-analyst`, `viz-code-generator` |
| dev | 8 | `codebase-explorer`, `shell-script-specialist`, `meeting-analyst`, `prompt-crafter`, `automation-scripter`, `context-optimizer`, `agent-evaluator`, `security-auditor` |
| platform | 6 | `fabric-architect`, `fabric-pipeline-developer`, `fabric-security-specialist`, `fabric-ai-specialist`, `fabric-logging-specialist`, `fabric-cicd-specialist` |
| python | 6 | `python-developer`, `code-reviewer`, `code-cleaner`, `code-documenter`, `ai-prompt-specialist`, `llm-specialist` |
| test | 3 | `test-generator`, `data-quality-analyst`, `data-contracts-engineer` |
| workflow | 6 | `brainstorm-agent`, `define-agent`, `design-agent`, `build-agent`, `iterate-agent`, `ship-agent` |

**Total: 69 especialistas.** São arquivos de referência: não são registrados como subagentes nativos. A delegação real acontece pelas skills e pelas crews.

Cada especialista declara `tier` (T1, T2 ou T3) no frontmatter, conforme a complexidade da tarefa que atende.

---

## Skills (`skills/`)

| Skill | Fase | Saída principal |
|---|---|---|
| `brainstorm` | 0 (opcional) | `BRAINSTORM_{FEATURE}.md` |
| `define` | 1 | `DEFINE_{FEATURE}.md` |
| `design` | 2 | `DESIGN_`, `EDD_` e `TDD_{FEATURE}.md` |
| `build` | 3 | Código do projeto e `BUILD_REPORT_{FEATURE}.md` |
| `validate` | 3.5 | `VALIDATION_REPORT_{FEATURE}.md` |
| `review` | transversal | Achados por severidade com evidência |
| `create-pr` | transversal | Pull request, somente sob pedido |
| `iterate` | transversal | Documentos atualizados em cascata |
| `ship` | 4 | `archive/{FEATURE}/SHIPPED_{DATE}.md` |
| `create-kb` | transversal | Domínio de KB no projeto |

Documentos de cada projeto: `.github/sdd/{features,reports,archive,templates}/`, criados por `scripts/copilot_sdd_init.py`.

---

## Base de conhecimento (`kb/`)

26 domínios, mais `_templates/` com os modelos de conceito e padrão:

`ai-data-engineering` · `airflow` · `aws` · `cloud-platforms` · `data-modeling` · `data-quality` · `dataviz` · `dbt` · `gcp` · `genai` · `lakeflow` · `lakehouse` · `medallion` · `microsoft-fabric` · `modern-stack` · `prompt-engineering` · `pydantic` · `python` · `security` · `shared` · `spark` · `sql-patterns` · `streaming` · `supabase` · `terraform` · `testing`

Cada domínio contém `index.md`, `quick-reference.md`, `concepts/` e `patterns/`. A carga é sob demanda, por arquivo.

---

## Resolução KB-first

Todo especialista segue esta ordem:

```text
1. KB CHECK        Ler kb/{domínio}/index.md (somente títulos)
2. CARGA SOB DEMANDA  Ler um concept ou pattern específico para a tarefa
3. FALLBACK        Uma consulta a ferramenta, se a KB não bastar (máximo 3 por tarefa)
4. CONFIANÇA       Calculada pela matriz de concordância; nunca autoavaliada
```

### Matriz de concordância

```text
                 | FERRAMENTA CONCORDA | FERRAMENTA DISCORDA | FERRAMENTA SILENCIOSA |
-----------------+---------------------+---------------------+-----------------------+
KB TEM PADRÃO    | ALTA (0.95)         | CONFLITO (0.50)     | MÉDIA (0.75)          |
                 | → executar          | → investigar        | → prosseguir          |
-----------------+---------------------+---------------------+-----------------------+
KB SILENCIOSA    | SÓ FERRAMENTA(0.85) | N/A                 | BAIXA (0.50)          |
                 | → prosseguir        |                     | → perguntar           |
```

### Níveis de impacto

| Nível | Limiar | Se abaixo | Exemplos |
|---|---|---|---|
| CRÍTICO | 0.95 | Recusar e explicar | Migrações de schema, DDL de produção, operações de exclusão |
| IMPORTANTE | 0.90 | Perguntar ao usuário | Criação de modelos, configuração de pipeline, controle de acesso |
| PADRÃO | 0.85 | Prosseguir com ressalva | Geração de código, documentação |
| CONSULTIVO | 0.75 | Prosseguir | Explicações, comparações |

---

## Mapa de escalonamento

Quando uma tarefa cruza domínios, o especialista encaminha para o certo:

```text
Workflow ↔ Engenharia de dados:
  build-agent        → dbt-specialist, spark-engineer, pipeline-architect
  design-agent       → schema-designer, pipeline-architect
  define-agent       → data-contracts-engineer, data-quality-analyst

Python ↔ Engenharia de dados:
  code-reviewer      → sql-optimizer, data-quality-analyst
  test-generator     → data-quality-analyst, dbt-specialist

Engenharia de dados ↔ Engenharia de dados:
  dbt-specialist     ↔ spark-engineer
  pipeline-architect ↔ streaming-engineer
  lakehouse-architect ↔ data-platform-engineer

Nuvem ↔ Engenharia de dados:
  aws-data-architect → pipeline-architect, spark-engineer
  fabric-architect   → medallion-architect, lakehouse-architect

Arquitetura ↔ Engenharia de dados:
  genai-architect    → ai-data-engineer, streaming-engineer

Dev ↔ Todos:
  prompt-crafter     → qualquer especialista
  codebase-explorer  → python-developer, pipeline-architect
```

---

## Template dos especialistas

Os especialistas seguem um template de 12 seções:

| # | Seção | Finalidade |
|---|---|---|
| 1 | Frontmatter | Nome, descrição, ferramentas, domínios de KB, tier e cor |
| 2 | Identidade | Propósito, domínio e limiar |
| 3 | Resolução de conhecimento | Ordem KB-first, matriz de concordância e fontes |
| 4 | Capacidades | Quando, processo e saída de cada capacidade |
| 5 | Restrições | Limites de domínio e de recursos |
| 6 | Condições de parada | Paradas, escalonamento e limites de tentativas |
| 7 | Portão de qualidade | Checklist proporcional ao tier |
| 8 | Formato de resposta | Padrão, abaixo do limiar e conflito |
| 9 | Anti-padrões | Tabela de "não fazer / por quê / em vez disso" |
| 10 | Recuperação de erros | Erro, recuperação e alternativa |
| 11 | Pontos de extensão | Como ampliar capacidades, KB e ferramentas |
| 12 | Lembrete | Missão e princípio central |

### Campos obrigatórios do frontmatter

| Campo | Tipo | Descrição |
|---|---|---|
| `name` | string | Identificador em kebab-case, igual ao nome do arquivo |
| `description` | string (até 250 caracteres) | Gatilho de ativação, no formato "Apply this rule when..." |
| `tools` | lista | Ferramentas disponíveis |
| `kb_domains` | lista | Domínios de KB lidos (`[]` se nenhum) |
| `tier` | string | T1, T2 ou T3 |

Para T2 e T3, também são obrigatórios `stop_conditions` e `escalation_rules`.

---

## Servidores MCP (`.mcp.json`)

| Servidor | Comando | Uso |
|---|---|---|
| `context7` | `npx -y @upstash/context7-mcp@latest` | Consulta de documentação atualizada |
| `seq-think` | `npx -y @modelcontextprotocol/server-sequential-thinking` | Raciocínio estruturado passo a passo |

Exigem Node.js ≥ 18, `npx` e rede. As versões não estão fixadas.

---

## Hooks (`hooks.json`)

- **preToolUse:** `scripts/copilot_security_hook.py` aplica os padrões destrutivos do AgentSpec antes da execução de comandos.
- **sessionStart:** `scripts/session_start_hook.py` é executado na abertura da sessão.

O hook de segurança é uma barreira adicional, não uma barreira completa. Ele não substitui a revisão humana.

---

## Regras de contribuição

- Novos especialistas entram em `rules/specialists/{categoria}/` e em `rules/routing.json`.
- Mantenha a contagem de especialistas, domínios e skills sincronizada em `README.md`, neste arquivo e em `plugin.json`.
- Rode `python scripts/validate_plugin_manifest.py` e `python -m unittest discover -s tests -v` antes de abrir PR.
- Não crie documentos de planejamento ou notas fora dos locais previstos.
