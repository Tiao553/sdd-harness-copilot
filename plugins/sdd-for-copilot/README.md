<p align="center">
  <img src="assets/logo.svg" width="96" alt="Logo AgentSpec SDD">
</p>

<div align="center">

# sdd-for-copilot

### Harness Engineering for Data Engineering

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Versão](https://img.shields.io/badge/vers%C3%A3o-3.1.1--copilot.1-green?style=flat-square)](CHANGELOG.md)
[![GitHub Copilot CLI](https://img.shields.io/badge/GitHub%20Copilot-CLI-black?style=flat-square)](https://github.com/features/copilot)

**Um agente de IA revisando seu pipeline de dados vai deixar passar coisas.**<br/>
**69 especialistas organizados por domínio, apoiados por 26 domínios de conhecimento, não deixam.**

[Sobre](#sobre) · [Instalação](#instalação) · [Início rápido](#início-rápido) · [Qual comando usar](#qual-comando-eu-preciso) · [Agentes](#agentes) · [Documentação](#documentação)

</div>

---

## Sobre

Bem-vindo ao **sdd-for-copilot**, um framework de **Harness Engineering** criado para Engenharia de Dados e empacotado como plugin do **GitHub Copilot CLI**.

Construir pipelines de dados com LLMs é difícil: modelos genéricos começam do zero, inventam SQL e desconhecem a arquitetura do seu projeto. Este plugin resolve isso combinando três pilares em um único motor cognitivo:

1. **Spec-Driven Development (SDD) para dados:** um fluxo de fases (brainstorm opcional → define → design → build → validate → review → create-pr → ship) em que cada linha de código parte de requisitos validados e de um design aprovado. Mudanças são incorporadas com `iterate`, que avalia os efeitos nos documentos relacionados.
2. **Especialistas e Base de Conhecimento (KB):** cinco crews de agentes, 69 especialistas de referência em 9 categorias e 26 domínios de KB (padrões Medallion, tipos de SCD, estratégias de partição). A resolução "KB-first" faz os agentes consultarem padrões estabelecidos antes de tomar decisões técnicas.
3. **Controle de execução e segurança:** agentes que declaram nível de confiança e condições de parada, portões de qualidade nas validações e hooks que bloqueiam operações destrutivas antes da execução.

O resultado transforma a capacidade bruta do LLM em uma expertise de Engenharia de Dados disciplinada e auditável.

---

## Atribuição

Este plugin é um port para o GitHub Copilot CLI de uma adaptação anterior do mesmo framework, que por sua vez é uma adaptação personalizada do projeto original **[AgentSpec](https://github.com/luanmorenommaciel/agentspec)**, de luanmorenommaciel. O histórico das versões está no [CHANGELOG](CHANGELOG.md). A licença MIT original é mantida em [`LICENSE`](LICENSE).

---

## Instalação

### Pré-requisitos

- **GitHub Copilot CLI** instalado e autenticado
- **Node.js** ≥ 18 (para os servidores MCP `context7` e `seq-think`)
- **Python** ≥ 3.10 (para os hooks de ciclo de vida e a validação do manifesto)

### Opção A: instalar direto do repositório

```bash
copilot plugin install Tiao553/sdd-harness-copilot:plugins/sdd-for-copilot
```

### Opção B: instalar a partir de um clone local

```bash
git clone https://github.com/Tiao553/sdd-harness-copilot.git
cd sdd-harness-copilot
copilot plugin install ./plugins/sdd-for-copilot
```

No Windows, o script abaixo sincroniza a cópia local, valida o plugin e, com `-VerifyLive`, confirma que ele foi registrado:

```powershell
powershell -ExecutionPolicy Bypass -File .\plugins\sdd-for-copilot\scripts\install_local_plugin.ps1 -VerifyLive
```

### Verificar a instalação

```bash
copilot plugin list
```

O plugin `sdd-for-copilot` deve aparecer na lista. Para atualizar ou remover, consulte `copilot plugin --help`. Remover o plugin não apaga os documentos SDD dos seus projetos.

### Inicializar um projeto

Em cada projeto que usará o fluxo SDD, crie a estrutura de documentos sem sobrescrever nada que já exista:

```bash
python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"
```

O comando cria `.github/sdd/features/`, `.github/sdd/reports/`, `.github/sdd/archive/` e `.github/sdd/templates/`. Os modelos são copiados apenas quando ausentes; execuções repetidas são seguras. `<plugin-root>` é a pasta onde o plugin está instalado.

---

## Início rápido

### Um pipeline em fases

```text
/brainstorm Pipeline diário de pedidos do Postgres para Snowflake em star schema
/define .github/sdd/features/BRAINSTORM_ORDERS_PIPELINE.md
/design .github/sdd/features/DEFINE_ORDERS_PIPELINE.md
/build .github/sdd/features/DESIGN_ORDERS_PIPELINE.md
/validate ORDERS_PIPELINE
/review
/create-pr
/ship ORDERS_PIPELINE
```

`/brainstorm` é opcional. `/create-pr` e `/ship` só executam o que você pedir: o fluxo não cria PR nem arquiva automaticamente.

### Pedidos diretos em linguagem natural

Para tarefas pontuais, descreva o que precisa. O roteamento em `rules/routing.json` escolhe o especialista adequado:

```text
Modele um star schema para analytics de e-commerce
Otimize esta query: models/marts/fct_orders.sql
Crie um data contract entre o time de pedidos e o analytics
```

---

## Qual comando eu preciso?

### Fluxo SDD

| Quero... | Comando | O que acontece |
|:--|:--|:--|
| Explorar uma ideia | `/brainstorm` | Compara abordagens, faz perguntas de descoberta e filtra escopo (YAGNI) |
| Capturar requisitos | `/define` | Requisitos estruturados com pontuação de clareza (mínimo 12/15) |
| Desenhar a arquitetura | `/design` | Manifesto de arquivos, arquitetura do pipeline e documentos EDD e TDD |
| Implementar | `/build` | Delega a especialistas conforme o tipo de arquivo e gera o relatório de build |
| Validar a entrega | `/validate` | Portão multi-crew: especificação, código, entrega e veredito do conselho |
| Revisar mudanças | `/review` | Revisão de código, configuração ou documentação com severidade e evidência |
| Abrir pull request | `/create-pr` | Prepara a PR a partir das mudanças, sob seu pedido |
| Arquivar o trabalho | `/ship` | Arquiva a feature com lições aprendidas e atualiza a KB, se aplicável |
| Atualizar após mudanças | `/iterate` | Atualiza os documentos das fases com propagação em cascata |
| Criar um domínio de KB | `/create-kb` | Cria ou atualiza um domínio de base de conhecimento no projeto |

### Engenharia de dados (linguagem natural)

| Quero... | Peça algo como... | Especialista de referência |
|:--|:--|:--|
| Desenhar um pipeline ou DAG | "Desenhe um DAG diário com Airflow" | `pipeline-architect`, `airflow-specialist` |
| Modelar um star schema | "Modele um star schema para e-commerce" | `schema-designer` |
| Adicionar checks de qualidade | "Crie checks de qualidade para stg_orders" | `data-quality-analyst` |
| Otimizar SQL lento | "Otimize esta query" | `sql-optimizer` |
| Escolher Iceberg ou Delta | "Compare Iceberg e Delta Lake para este lakehouse" | `lakehouse-architect` |
| Definir camadas Bronze/Silver/Gold | "Defina as camadas medallion deste projeto" | `medallion-architect` |
| Criar um pipeline RAG ou de embeddings | "Projete um pipeline de embeddings" | `ai-data-engineer` |
| Criar um contrato de dados | "Crie um data contract entre pedidos e analytics" | `data-contracts-engineer` |
| Migrar SSIS ou Informatica | "Planeje a migração deste pacote SSIS para dbt" | `migration-architect`, `dbt-specialist` |
| Escrever modelos dbt | "Crie o modelo staging de orders com testes" | `dbt-specialist` |
| Escrever jobs Spark | "Escreva um job PySpark para os pedidos diários" | `spark-engineer` |

---

## Como funciona

```text
  BRAINSTORM ──► DEFINE ──► DESIGN ──► BUILD ──► VALIDATE ──► REVIEW ──► CREATE-PR ──► SHIP
  Explorar       Escopo e   Manifesto  Delegação  Crews de    Revisão    Pull request  Arquivo e
  abordagens     requisitos de arquivos aos        validação   de código  sob pedido    lições
                 (DEFINE)   (DESIGN,  especialistas (SpecCrew,  e docs
                            EDD, TDD)              CodeCrew,
                                                   DeliveryCrew,
                                                   CouncilCrew)
                                                          │
                                                          ▼
                                                  VALIDATION_REPORT
                                                  + gate PASS/CONDITIONAL/BLOCKED

                          ↻ /iterate
                    Atualizações em cascata
```

**Correspondência de agentes:** se o seu DESIGN especifica modelos dbt, um job PySpark e um DAG do Airflow, o plugin direciona o trabalho a `dbt-specialist`, `spark-engineer` e `pipeline-architect`.

**Requisitos mudaram?** `/iterate` atualiza qualquer documento de fase e detecta os documentos a jusante que precisam ser revistos.

---

## Agentes

### Crews de validação (`agents/`)

Cinco agentes nativos do Copilot CLI sustentam a fase de validação e a segurança:

| Crew | Papel |
|:--|:--|
| `spec-crew` | SpecCrew: avalia a implementação contra requisitos do DEFINE, histórias de usuário e critérios de aceite. Produz a pontuação de conformidade funcional (0–100). |
| `code-crew` | CodeCrew: avalia padrões de arquitetura, análise estática, tipagem, SQL, qualidade de dados e testes. Produz a pontuação de qualidade técnica (0–100). |
| `delivery-crew` | DeliveryCrew: compara o planejado com o entregue e avalia prontidão operacional, observabilidade, rollback e runbooks. |
| `council-crew` | CouncilCrew: consolida as pontuações e emite o veredito final (PASS, CONDITIONAL ou BLOCKED) com o relatório de validação. |
| `security-auditor` | Auditor de segurança: intercepta comandos destrutivos, procura segredos embutidos e verifica políticas de IAM na nuvem. |

### Especialistas (`rules/specialists/`)

São 69 especialistas em 9 categorias. Cada um segue o mesmo framework cognitivo: KB-first, confiança calculada a partir de evidências, escalonamento para o especialista certo quando o assunto está fora do seu domínio e portão de qualidade antes de respostas substantivas.

| Categoria | Qtd. | Foco |
|:--|:--:|:--|
| **Architect** | 9 | Schema, pipeline, camadas medallion, lakehouse, migração, sistemas GenAI |
| **Cloud** | 11 | AWS Lambda, GCP, Supabase, CI/CD, GitHub Actions |
| **Data Engineering** | 15 | dbt, Spark, Airflow, streaming, Lakeflow, otimização SQL, Qdrant |
| **Data Viz** | 5 | Recomendação de gráficos, dashboards, Power BI, storytelling, código de visualização |
| **Dev** | 8 | Exploração de código, scripts de shell, análise de reuniões, prompts, automação, segurança |
| **Platform** | 6 | Microsoft Fabric (arquitetura, pipelines, segurança, IA, logging, CI/CD) |
| **Python** | 6 | Revisão de código, documentação, limpeza, engenharia de prompts, LLMs |
| **Test** | 3 | Geração de testes, análise de qualidade de dados, contratos de dados |
| **Workflow** | 6 | Brainstorm, define, design, build, ship e iterate |

Os especialistas são arquivos de referência lidos sob demanda; o roteamento completo está em `rules/routing.json`. A execução delegada acontece pelas crews e pelas skills.

---

## Skills

As dez skills do catálogo estão em `skills/*/SKILL.md`:

| Skill | Função |
|:--|:--|
| `brainstorm` | Exploração de ideias e escolha de abordagem |
| `define` | Requisitos com pontuação de clareza |
| `design` | Arquitetura, manifesto de arquivos, EDD e TDD |
| `build` | Implementação com delegação a especialistas e relatório de build |
| `validate` | Validação multi-crew com relatório e veredito |
| `review` | Revisão de código, configuração ou documentação |
| `create-pr` | Preparação de pull request sob pedido explícito |
| `iterate` | Atualização de documentos com análise de cascata |
| `ship` | Arquivamento com lições aprendidas |
| `create-kb` | Criação ou atualização de domínio de KB no projeto |

---

## Base de conhecimento (`kb/`)

Há 26 domínios de conhecimento e a pasta `_templates/` com os modelos de conceito e de padrão. Cada domínio contém `index.md`, `quick-reference.md`, `concepts/` e `patterns/` com código de produção. Os agentes carregam um domínio sob demanda, nunca todos de uma vez.

| Categoria | Domínios |
|:--|:--|
| **Engenharia de dados** | `dbt` · `spark` · `sql-patterns` · `airflow` · `streaming` |
| **Modelagem e qualidade** | `data-modeling` · `data-quality` · `medallion` · `dataviz` |
| **Infraestrutura** | `lakehouse` · `lakeflow` · `cloud-platforms` · `terraform` |
| **Nuvem** | `aws` · `gcp` · `microsoft-fabric` · `supabase` |
| **IA e stack moderna** | `ai-data-engineering` · `modern-stack` · `genai` · `prompt-engineering` |
| **Fundamentos e governança** | `pydantic` · `python` · `testing` · `security` · `shared` |

Conhecimento novo criado para um projeto deve ser salvo na KB do próprio projeto (por exemplo, `.github/kb/`), e não apenas no cache do plugin.

---

## Hooks de segurança

`hooks.json` registra dois hooks de ciclo de vida:

| Hook | Script | Função |
|:--|:--|:--|
| `preToolUse` (guarda de segurança) | `scripts/copilot_security_hook.py` | Bloqueia padrões destrutivos do AgentSpec, como `rm -rf /`, `DROP DATABASE`, `TRUNCATE TABLE prod`, `git push --force` e `git reset --hard` |
| `sessionStart` | `scripts/session_start_hook.py` | Executa na abertura da sessão (inicialização do plugin) |

O hook é uma barreira adicional, não uma barreira completa. Os padrões são os do projeto original e não substituem a revisão humana de comandos e de código gerado. Antes de confiar no bloqueio, confirme que o hook está habilitado no Copilot CLI.

---

## Servidores MCP

`.mcp.json` declara dois servidores:

```text
.mcp.json
├── context7   — documentação atualizada (npx -y @upstash/context7-mcp@latest)
└── seq-think  — raciocínio estruturado passo a passo (npx -y @modelcontextprotocol/server-sequential-thinking)
```

Ambos exigem Node.js, `npx` e acesso à rede. As versões não estão fixadas, então a primeira execução baixa a versão mais recente disponível.

---

## Estrutura de pastas

```text
sdd-for-copilot/
├── plugin.json              # Manifesto do plugin
├── hooks.json               # Hooks de ciclo de vida (preToolUse e sessionStart)
├── .mcp.json                # Servidores MCP (context7, seq-think)
├── LICENSE                  # Licença MIT
├── assets/logo.svg          # Ícone do plugin
├── agents/                  # 5 crews de validação (*.agent.md)
├── skills/                  # 10 skills SDD e de KB (SKILL.md)
├── rules/                   # AGENTS.md, routing.json e specialists/ (69 especialistas)
├── kb/                      # 26 domínios de KB e _templates/
├── sdd/                     # Templates de documentos e arquitetura do fluxo
├── scripts/                 # Inicializador, hooks, instalador local e validador de manifesto
├── docs/                    # Validação do fluxo e arquitetura das crews
└── tests/                   # Testes do plugin para GitHub Copilot
```

Nos seus projetos, o fluxo SDD cria:

```text
seu-projeto/
└── .github/
    └── sdd/
        ├── features/        # BRAINSTORM, DEFINE, DESIGN, EDD e TDD ativos
        ├── reports/         # BUILD_REPORT e VALIDATION_REPORT
        ├── archive/         # Features concluídas (SHIPPED)
        └── templates/       # Modelos copiados pelo inicializador
```

---

## Documentação

| Recurso | Conteúdo |
|:--|:--|
| [Fluxo SDD para Copilot](COPILOT_WORKFLOW.md) | Fases, documentos e regras de execução do fluxo |
| [AGENTS.md](AGENTS.md) | Inventário, arquitetura em camadas e convenções dos agentes |
| [Validação do port](docs/COPILOT_VALIDACAO.md) | O que foi verificado, o que é limitação e o que ainda falta testar |
| [Arquitetura do /validate](docs/validate-crew-architecture.html) | Desenho das crews do portão da Fase 3.5 |
| [Changelog](CHANGELOG.md) | Histórico de versões |
| [Política de segurança](SECURITY.md) | Orientações de segurança e como reportar vulnerabilidades |

---

## Contribuindo

Contribuições são bem-vindas por pull request. Antes de abrir um PR, rode:

```bash
python scripts/validate_plugin_manifest.py
python -m unittest discover -s tests -v
pre-commit run --all-files
```

**Áreas:** especialistas · domínios de KB · skills · documentação

---

## Licença

MIT. Veja [LICENSE](LICENSE).

---

<div align="center">

[Fluxo](COPILOT_WORKFLOW.md) · [Changelog](CHANGELOG.md) · [Segurança](SECURITY.md)

Construído para o **GitHub Copilot CLI**

</div>
