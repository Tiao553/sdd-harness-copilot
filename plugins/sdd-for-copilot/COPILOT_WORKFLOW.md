# Fluxo SDD para GitHub Copilot

Skills disponíveis: `brainstorm`, `define`, `design`, `build`, `validate`,
`review`, `create-pr`, `iterate`, `ship` e `create-kb`. A inicialização dos
arquivos do projeto é executada sob demanda por `scripts/copilot_sdd_init.py`:

```bash
python "<plugin-root>/scripts/copilot_sdd_init.py" "<project-root>"
```

O fluxo típico é brainstorm opcional → define → design (DESIGN, EDD e TDD) →
build → validate → review → create-pr → ship, quando aplicável. Use `iterate`
para incorporar mudanças e avaliar seus efeitos nos documentos relacionados.
Não crie PR nem arquive automaticamente: siga o pedido e as instruções atuais.

## Onde ficam os documentos

Os documentos de cada projeto ficam em `.github/sdd/`:

| Pasta | Conteúdo |
|:--|:--|
| `.github/sdd/features/` | BRAINSTORM, DEFINE, DESIGN, EDD e TDD ativos |
| `.github/sdd/reports/` | BUILD_REPORT e VALIDATION_REPORT |
| `.github/sdd/archive/` | Features concluídas, com o SHIPPED |
| `.github/sdd/templates/` | Modelos copiados pelo inicializador |

Modelos, contratos, especialistas e a KB distribuída ficam na raiz instalada do
plugin e são lidos sob demanda. As KBs criadas para o usuário devem ser
persistidas no projeto (por exemplo, `.github/kb/`) ou em outro destino
escolhido, nunca apenas no cache do plugin. Especialistas em Markdown são
referências: a delegação real acontece pelas crews de `agents/` e pelas skills.

## Fases

| Fase | Skill | Entrada | Saída | Critério de conclusão |
|:--|:--|:--|:--|:--|
| 0. Brainstorm (opcional) | `brainstorm` | Ideia ou problema | `BRAINSTORM_{FEATURE}.md` | Abordagens comparadas e escopo inicial |
| 1. Define | `define` | Brainstorm ou pedido | `DEFINE_{FEATURE}.md` | Pontuação de clareza mínima de 12/15 |
| 2. Design | `design` | DEFINE | `DESIGN_{FEATURE}.md`, `EDD_{FEATURE}.md`, `TDD_{FEATURE}.md` | Manifesto de arquivos completo e plano de schema |
| 3. Build | `build` | DESIGN | Código do projeto e `BUILD_REPORT_{FEATURE}.md` | Testes e verificações do build executados |
| 3.5. Validate | `validate` | BUILD_REPORT, DEFINE e DESIGN | `VALIDATION_REPORT_{FEATURE}.md` | Veredito das crews (PASS, CONDITIONAL ou BLOCKED) |
| Review | `review` | Mudanças do projeto | Achados por severidade com evidência | Achados registrados com caminho e linha |
| Create PR | `create-pr` | Mudanças prontas | Pull request | Somente sob pedido explícito |
| 4. Ship | `ship` | Validação aprovada | `archive/{FEATURE}/SHIPPED_{DATE}.md` | Aceite verificado e lições registradas |
| Iterate | `iterate` | Mudança de requisito ou design | Documentos atualizados em cascata | Efeitos nos documentos relacionados avaliados |

## Exemplos

```text
/brainstorm Pipeline diário de pedidos do Postgres para Snowflake
/define .github/sdd/features/BRAINSTORM_ORDERS_PIPELINE.md
/design .github/sdd/features/DEFINE_ORDERS_PIPELINE.md
/build .github/sdd/features/DESIGN_ORDERS_PIPELINE.md
/validate ORDERS_PIPELINE
/ship ORDERS_PIPELINE
```

## Regras de execução

- Leia o documento da fase anterior antes de iniciar a próxima. Se ele não
  existir, peça a criação dele em vez de inventar o conteúdo.
- Use o nome da feature em maiúsculas com underscores, por exemplo
  `ORDERS_PIPELINE`, em todos os nomes de arquivo.
- Não sobrescreva documentos existentes sem confirmação. Ao atualizar, preserve
  o conteúdo válido e registre as alterações.
- Ao arquivar com `ship`, mova os documentos ativos de `features/` e `reports/`
  para `archive/{FEATURE}/`.
- Os contratos de fase ficam em `<plugin-root>/sdd/architecture/WORKFLOW_CONTRACTS.yaml`.
- Registre no relatório o que foi executado de fato. Uma etapa não executada
  deve aparecer como não verificada, nunca como concluída.
