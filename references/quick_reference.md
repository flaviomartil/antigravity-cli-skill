# Antigravity CLI - Referência Rápida

## Comandos Essenciais

### Listagem e Visualização

```bash
# Lista todas as tarefas
antigravity-cli list-tasks

# Mostra tarefa por GUID
antigravity-cli show-task 2e0378d5-d3cb-4ffd-b3a1-89b853374080

# Mostra tarefa por índice (1-based)
antigravity-cli show-task 1

# Status agrupado (completed/in-progress/todo)
antigravity-cli task-status <GUID>

# Ver artifact específico (última versão)
antigravity-cli show-version <GUID> implementation_plan

# Ver versão específica
antigravity-cli show-version <GUID> walkthrough 5
```

### Modificação

```bash
# Criar nova tarefa
antigravity-cli new-task "Task Name"

# Atualizar status de subtask
antigravity-cli update-task --primarytask 1 --subtask 3 --state completed

# Definir task boundary
antigravity-cli update-task \
  --primarytask 1 \
  --artifacttype implementation_plan \
  --summary "Description" \
  --state EXECUTION

# Escrever artifact
antigravity-cli write-artifact \
  --artifacttype implementation_plan \
  --primarytask 1 \
  --filepath ./src/file.py \
  --summary "Added feature X"

# Atualizar metadata
antigravity-cli update-metadata <GUID> task summary "New summary"
```

### Backup e Versionamento

```bash
# Recuperar backup específico
antigravity-cli get-backup-file \
  --artifacttype implementation_plan \
  --primarytask 1 \
  --version 2
```

## Estrutura de Diretórios

```
~/.gemini/antigravity/brain/
└── <GUID>/
    ├── task.md                              # Checklist principal
    ├── task.md.metadata.json                # Metadata (version, updatedAt, summary)
    ├── task.md.resolved.1                   # Backup versão 1
    ├── task.md.resolved.1.metadata.json
    ├── task.md.resolved.2                   # Backup versão 2
    ├── task.md.resolved.2.metadata.json
    ├── implementation_plan.md
    ├── implementation_plan.md.metadata.json
    ├── implementation_plan.md.resolved.N
    ├── walkthrough.md
    ├── walkthrough.md.metadata.json
    └── walkthrough.md.resolved.N
```

## Formato de Metadata

```json
{
  "artifactType": "ARTIFACT_TYPE_TASK",
  "summary": "Brief description of the artifact",
  "updatedAt": "2026-05-18T20:30:00Z",
  "version": 3,
  "sourceFile": "original_filename.md"
}
```

### Artifact Types

- `ARTIFACT_TYPE_TASK` — Checklist da tarefa
- `ARTIFACT_TYPE_IMPLEMENTATION_PLAN` — Plano de implementação
- `ARTIFACT_TYPE_WALKTHROUGH` — Documentação/walkthrough
- `ARTIFACT_TYPE_OTHER` — Artifacts customizados

## Estados

### Subtask States
- `completed` — Tarefa concluída
- `in-progress` — Em andamento
- `todo` — Pendente

### Boundary States
- `PLANNING` — Fase de planejamento
- `EXECUTION` — Fase de execução
- `VERIFICATION` — Fase de verificação

## Formato de Output

### list-tasks
```
[1] Update Testing Tools (Version 3, 2026-05-18 1:23pm) GUID: 2e0378d5-d3cb-4ffd-b3a1-89b853374080
[2] Optimize Memory (Version 2, 2026-05-17 9:15am) GUID: 9035d51e-bd3b-4bf2-96b6-b6266ede3b9c
```

### show-task
```
Update Testing Tools (Version 3, 2026-05-18 1:23pm)
--- TASK CHECKLIST ---
# Task: Update Testing Tools

- [x] Implement Project tests
- [ ] Implement Database tests
- [ ] Validate performance metrics
```

### task-status
```
Completed Tasks:
[0] Implement AI-Powered Code Review

In-Progress Tasks:
[1] Review architecture design

Todo List:
[2] Write unit tests
[3] Deploy to production
```

## Integração Python

```python
from antigravity_wrapper import AntigravityCLI

cli = AntigravityCLI()

# Lista tarefas
tasks = cli.list_tasks()
for task in tasks:
    print(f"{task['name']} (v{task['version']})")

# Status de uma tarefa
status = cli.task_status(tasks[0]['guid'])
print(f"Completed: {len(status['completed'])}")
print(f"In Progress: {len(status['in_progress'])}")
print(f"Todo: {len(status['todo'])}")

# Criar nova tarefa
guid = cli.new_task("New Feature")

# Atualizar status
cli.update_task_status(guid, 0, "in-progress")
```

## Integração Bash

```bash
#!/bin/bash

# Lista tarefas e extrai GUIDs
antigravity-cli list-tasks | while read -r line; do
    if [[ $line =~ GUID:\ ([a-f0-9-]+) ]]; then
        guid="${BASH_REMATCH[1]}"
        echo "Processing task: $guid"
        
        # Faz algo com cada tarefa
        antigravity-cli task-status "$guid"
    fi
done
```

## Troubleshooting

### Erro: "No module named 'pytz'"
```bash
pip install pytz
```

### Erro: "Antigravity brain directory not found"
```bash
# O diretório é criado pelo Antigravity (Gemini Code Assist)
# Use o Antigravity pelo menos uma vez para criar:
# ~/.gemini/antigravity/brain/
```

### Erro: "Task not found"
```bash
# Verifique se o GUID está correto
antigravity-cli list-tasks

# Ou use índice numérico (1-based)
antigravity-cli show-task 1
```

### Erro: "Invalid metadata JSON"
```bash
# Metadata corrompido - recrie manualmente:
cat > ~/.gemini/antigravity/brain/<GUID>/task.md.metadata.json << EOF
{
  "artifactType": "ARTIFACT_TYPE_TASK",
  "summary": "Task description",
  "updatedAt": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "version": 1
}
EOF
```

## Exemplos de Uso

### Backup Automático Diário

```bash
#!/bin/bash
# backup_antigravity.sh

BACKUP_DIR="$HOME/antigravity-backups/$(date +%Y%m%d)"
mkdir -p "$BACKUP_DIR"

antigravity-cli list-tasks | grep "GUID:" | while read -r line; do
    guid=$(echo "$line" | grep -oP 'GUID: \K[a-f0-9-]+')
    cp -r "$HOME/.gemini/antigravity/brain/$guid" "$BACKUP_DIR/"
done

echo "Backup completed: $BACKUP_DIR"
```

### Relatório de Progresso

```bash
#!/bin/bash
# progress_report.sh

echo "Antigravity Progress Report - $(date)"
echo "======================================"

antigravity-cli list-tasks | grep "GUID:" | while read -r line; do
    guid=$(echo "$line" | grep -oP 'GUID: \K[a-f0-9-]+')
    name=$(echo "$line" | grep -oP '\[\d+\] \K[^(]+')
    
    echo ""
    echo "Task: $name"
    
    status=$(antigravity-cli task-status "$guid")
    completed=$(echo "$status" | grep -A 100 "Completed Tasks:" | grep "^\[" | wc -l)
    todo=$(echo "$status" | grep -A 100 "Todo List:" | grep "^\[" | wc -l)
    total=$((completed + todo))
    
    if [ $total -gt 0 ]; then
        progress=$((completed * 100 / total))
        echo "  Progress: $progress% ($completed/$total)"
    fi
done
```

### Sincronização com Git

```bash
#!/bin/bash
# sync_to_git.sh

REPO_DIR="$HOME/antigravity-git-backup"

# Cria repo se não existir
if [ ! -d "$REPO_DIR/.git" ]; then
    mkdir -p "$REPO_DIR"
    cd "$REPO_DIR"
    git init
fi

# Copia artifacts
rsync -av --delete \
    "$HOME/.gemini/antigravity/brain/" \
    "$REPO_DIR/"

# Commit
cd "$REPO_DIR"
git add .
git commit -m "Backup $(date +%Y-%m-%d\ %H:%M:%S)" || true
```

## Referências

- Repositório: https://github.com/michaelw9999/antigravity-cli
- Antigravity (Gemini Code Assist): https://cloud.google.com/gemini/docs/code-assist
- Python Wrapper: `scripts/antigravity_wrapper.py`
- Exemplos: `scripts/integration_examples.py`
