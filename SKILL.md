---
name: antigravity-cli
description: Interface CLI para interagir com tarefas do Antigravity (Google Gemini) — listar, visualizar, atualizar e versionar artifacts
tags: [antigravity, gemini, cli, task-management, artifacts, versioning]
version: 1.0.0
---

# Antigravity CLI

Interface de linha de comando para interagir com os artifacts de tarefas do Antigravity (Google Gemini Code Assist). Permite examinar, atualizar e versionar tarefas sem usar o Antigravity diretamente.

⚠️ **Nota**: Este projeto é não-oficial e não está associado ao Google. "Antigravity" e "Gemini" são marcas registradas do Google LLC.

## Quando Usar

- Listar todas as tarefas do Antigravity
- Visualizar checklists e status de tarefas
- Acessar versões anteriores de artifacts
- Atualizar metadata de tarefas
- Criar novas tarefas programaticamente
- Integrar Antigravity com outros agentes AI
- Recuperar backups de artifacts

## Estrutura de Artifacts do Antigravity

O Antigravity armazena tarefas em `~/.gemini/antigravity/brain/<GUID>/`:

```
~/.gemini/antigravity/brain/<GUID>/
├── task.md                              # Checklist da tarefa
├── task.md.metadata.json                # Metadata (version, updatedAt, summary)
├── implementation_plan.md               # Plano de implementação
├── implementation_plan.md.metadata.json
├── walkthrough.md                       # Walkthrough da solução
├── walkthrough.md.metadata.json
├── *.md.resolved.N                      # Versões anteriores (backups)
└── *.md.resolved.N.metadata.json        # Metadata das versões
```

### Metadata JSON

Cada artifact tem um arquivo `.metadata.json`:

```json
{
  "artifactType": "ARTIFACT_TYPE_TASK",
  "summary": "Brief description",
  "updatedAt": "2026-05-18T20:30:00Z",
  "version": 3
}
```

**Artifact Types**:
- `ARTIFACT_TYPE_TASK` — Checklist da tarefa
- `ARTIFACT_TYPE_IMPLEMENTATION_PLAN` — Plano de implementação
- `ARTIFACT_TYPE_WALKTHROUGH` — Walkthrough/documentação
- `ARTIFACT_TYPE_OTHER` — Outros artifacts customizados

## Instalação

### 1. Clone o Repositório

```bash
git clone https://github.com/michaelw9999/antigravity-cli.git
cd antigravity-cli
```

### 2. Instale Dependências

```bash
pip install pytz
```

### 3. Torne Executável

```bash
chmod +x antigravity-cli.py

# Opcional: adicione ao PATH
sudo ln -s $(pwd)/antigravity-cli.py /usr/local/bin/antigravity-cli
```

## Comandos Principais

### Listar Todas as Tarefas

```bash
antigravity-cli.py list-tasks
```

**Output**:
```
[1] Update Testing Tools (Version 3, 2026-05-18 1:23pm) GUID: 2e0378d5-d3cb-4ffd-b3a1-89b853374080
[2] Optimize Memory (Version 2, 2026-05-17 9:15am) GUID: 9035d51e-bd3b-4bf2-96b6-b6266ede3b9c
[3] Implement Pipeline (Version 1, 2026-05-16 4:30pm) GUID: a1c2c3d4-e5f6-7a90-g1h2-i3j4k5l6m7n8
```

### Visualizar Tarefa

Aceita GUID ou índice numérico (1-based):

```bash
# Por GUID
antigravity-cli.py show-task 2e0378d5-d3cb-4ffd-b3a1-89b853374080

# Por índice
antigravity-cli.py show-task 1
```

**Output**:
```
Update Testing Tools (Version 3, 2026-05-18 1:23pm)
--- TASK CHECKLIST ---
# Task: Update Testing Tools

- [x] Implement Project tests
- [ ] Implement Database tests
- [ ] Validate performance metrics
```

### Ver Artifact Específico

```bash
# Ver última versão do implementation plan
antigravity-cli.py show-version <GUID> implementation_plan

# Ver versão específica
antigravity-cli.py show-version <GUID> walkthrough 5
```

**Artifacts disponíveis**: `task`, `implementation_plan`, `walkthrough`

### Status da Tarefa

Agrupa subtasks por status:

```bash
antigravity-cli.py task-status <GUID>
```

**Output**:
```
Completed Tasks:
[0] Implement AI-Powered Code Review

In-Progress Tasks:
[1] Review architecture design

Todo List:
[2] Write unit tests
[3] Deploy to production
```

## Comandos Avançados

### Criar Nova Tarefa

```bash
antigravity-cli.py new-task "Implement AI-Powered Code Review"
```

**Output**:
```
Created new task 2e0378d5-d2cb-4ffd-b3a1-89c853374080 with name 'Implement AI-Powered Code Review'
```

### Atualizar Status de Subtask

```bash
# Por GUID
antigravity-cli.py update-task \
  --primarytask 2e0378d5-d2cb-4ffd-b3a1-89c853374080 \
  --subtask 3 \
  --state completed

# Por índice
antigravity-cli.py update-task \
  --primarytask 1 \
  --subtask 5 \
  --state in-progress
```

**Estados válidos**: `completed`, `in-progress`, `todo`

### Definir Task Boundary

```bash
# Criar nova task com boundary
antigravity-cli.py update-task \
  --artifacttype implementation_plan \
  --summary "Refactor authentication" \
  --state EXECUTION

# Atualizar task existente
antigravity-cli.py update-task \
  --primarytask 1 \
  --artifacttype task \
  --summary "Updated scope" \
  --state VERIFICATION
```

**Estados de boundary**: `PLANNING`, `EXECUTION`, `VERIFICATION`

### Escrever Artifact

Salva arquivo do workspace para o diretório da task com versionamento automático:

```bash
antigravity-cli.py write-artifact \
  --artifacttype implementation_plan \
  --primarytask 1 \
  --filepath ./src/algorithm.py \
  --summary "Added optimized sorting algorithm"
```

**Output**:
```
Wrote artifact algorithm to task 2e0378d5-d2cb-4afc-b3a1-89c843374d80 (version 3)
```

O nome do artifact é derivado do filename (sem extensão):
- `./src/analysis.md` → artifact: `analysis`
- `./docs/walkthrough.md` → artifact: `walkthrough`

### Recuperar Backup

```bash
antigravity-cli.py get-backup-file \
  --artifacttype implementation_plan \
  --primarytask 1 \
  --version 2
```

Retorna o conteúdo do arquivo `.resolved.2` (versão 2).

### Atualizar Metadata

```bash
antigravity-cli.py update-metadata \
  <GUID> \
  task \
  summary \
  "Updated task summary with new context"
```

**Campos válidos**: `summary`, `version`, `updatedAt` (e campos customizados)

## Casos de Uso

### 1. Integração com Hermes Agent

```python
import subprocess
import json

def list_antigravity_tasks():
    """Lista todas as tarefas do Antigravity."""
    result = subprocess.run(
        ["antigravity-cli.py", "list-tasks"],
        capture_output=True,
        text=True
    )
    return result.stdout

def get_task_details(task_index: int):
    """Busca detalhes de uma tarefa por índice."""
    result = subprocess.run(
        ["antigravity-cli.py", "show-task", str(task_index)],
        capture_output=True,
        text=True
    )
    return result.stdout

# Uso
tasks = list_antigravity_tasks()
print(tasks)

details = get_task_details(1)
print(details)
```

### 2. Sincronizar com Sistema Externo

```python
import subprocess
import json
from pathlib import Path

def sync_antigravity_to_kanban():
    """Sincroniza tarefas do Antigravity para Kanban."""
    # Lista tarefas
    result = subprocess.run(
        ["antigravity-cli.py", "list-tasks"],
        capture_output=True,
        text=True
    )
    
    # Parse output
    for line in result.stdout.strip().split('\n'):
        if line.startswith('['):
            # Extrai informações
            # [1] Task Name (Version 3, 2026-05-18 1:23pm) GUID: xxx
            parts = line.split('GUID: ')
            guid = parts[1].strip()
            
            # Busca status
            status_result = subprocess.run(
                ["antigravity-cli.py", "task-status", guid],
                capture_output=True,
                text=True
            )
            
            # Cria card no Kanban
            # ... (implementação específica)
```

### 3. Backup Automático de Artifacts

```bash
#!/bin/bash
# backup_antigravity.sh

BACKUP_DIR="$HOME/antigravity-backups/$(date +%Y%m%d)"
mkdir -p "$BACKUP_DIR"

# Lista todas as tarefas
antigravity-cli.py list-tasks | while read -r line; do
    if [[ $line =~ GUID:\ ([a-f0-9-]+) ]]; then
        guid="${BASH_REMATCH[1]}"
        
        # Copia diretório da task
        cp -r "$HOME/.gemini/antigravity/brain/$guid" "$BACKUP_DIR/"
        
        echo "Backed up task: $guid"
    fi
done

echo "Backup completed: $BACKUP_DIR"
```

### 4. Monitorar Progresso de Tarefas

```python
import subprocess
import time

def monitor_task_progress(guid: str, interval: int = 60):
    """Monitora progresso de uma tarefa."""
    while True:
        result = subprocess.run(
            ["antigravity-cli.py", "task-status", guid],
            capture_output=True,
            text=True
        )
        
        print(f"\n=== Task Status at {time.strftime('%H:%M:%S')} ===")
        print(result.stdout)
        
        # Verifica se todas as subtasks estão completas
        if "Todo List:" not in result.stdout:
            print("\n✓ All tasks completed!")
            break
        
        time.sleep(interval)

# Uso
monitor_task_progress("2e0378d5-d3cb-4ffd-b3a1-89b853374080", interval=300)
```

## Pitfalls

1. **Dependência pytz**: O CLI requer `pytz` para conversão de timezone. Instale com `pip install pytz`.

2. **Diretório Antigravity Ausente**: Se `~/.gemini/antigravity/brain/` não existir, o CLI falhará. Certifique-se de ter usado o Antigravity pelo menos uma vez.

3. **Índices 1-based**: Os índices numéricos começam em 1, não 0. `show-task 1` refere-se à primeira tarefa listada.

4. **GUIDs vs Índices**: Comandos aceitam tanto GUID completo quanto índice numérico. Use índices para conveniência, GUIDs para scripts.

5. **Metadata Automático**: Ao usar `write-artifact`, o CLI incrementa automaticamente a versão e atualiza `updatedAt`. Não edite metadata manualmente.

6. **Artifact Naming**: O nome do artifact é derivado do filename sem extensão. `./src/plan.md` vira artifact `plan`, não `plan.md`.

7. **Versioning Incremental**: Versões são incrementais (1, 2, 3...). Não há como "pular" versões ou usar versionamento semântico.

8. **Concurrent Access**: O CLI não implementa locking. Evite modificar a mesma task simultaneamente de múltiplos processos.

## Integração com Anything-CLI

Para usar com anything-cli, adicione ao seu `~/.anything-cli/config.yaml`:

```yaml
tools:
  antigravity:
    command: "antigravity-cli.py"
    description: "Interact with Antigravity task artifacts"
    subcommands:
      list: "list-tasks"
      show: "show-task {task_id}"
      status: "task-status {task_id}"
      new: "new-task {task_name}"
```

Uso:
```bash
anything antigravity list
anything antigravity show 1
anything antigravity status 2e0378d5-d3cb-4ffd-b3a1-89b853374080
```

## Verificação

Teste se o CLI está funcionando:

```bash
# Verifica instalação
antigravity-cli.py --help

# Lista tarefas (requer Antigravity ter sido usado antes)
antigravity-cli.py list-tasks

# Se não houver tarefas, crie uma de teste
antigravity-cli.py new-task "Test Task"
antigravity-cli.py list-tasks
```

## Referências

- Repositório: https://github.com/michaelw9999/antigravity-cli
- Antigravity (Google Gemini Code Assist): https://cloud.google.com/gemini/docs/code-assist
- Anything-CLI: https://github.com/kevinschaich/anything-cli

## Limitações

- Apenas leitura/escrita de artifacts locais (não interage com API do Gemini)
- Não sincroniza automaticamente com Antigravity em execução
- Requer Python 3.6+ e pytz
- Não suporta artifacts customizados além de task/implementation_plan/walkthrough
