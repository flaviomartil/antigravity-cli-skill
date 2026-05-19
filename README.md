# Antigravity CLI Integration Skill

> **Hermes Agent Skill** for integrating with [Antigravity CLI](https://github.com/michaelw9999/antigravity-cli) — a command-line interface for Google Gemini Code Assist (Antigravity) task artifacts.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)

## Overview

This skill enables AI agents (like Hermes Agent, Claude Code, or any other AI assistant) to interact with Antigravity's task management system. It provides:

- 📋 **Task Listing** — View all Antigravity tasks with metadata
- 📊 **Status Tracking** — Monitor task progress and completion
- 🔄 **Version Control** — Access previous versions of artifacts
- 🤖 **Programmatic Access** — Create and update tasks via Python/Bash
- 💾 **Backup & Restore** — Automated artifact backup and recovery
- 🔗 **Integration Ready** — Works with Hermes Agent, Anything-CLI, and custom workflows

## What is Antigravity?

Antigravity is Google's AI-powered code assistant (part of Gemini Code Assist) that helps developers with task planning, implementation, and documentation. It stores tasks locally in `~/.gemini/antigravity/brain/` with a structured format.

This skill provides a bridge between Antigravity's local storage and external automation tools.

## Quick Start

### 1. Install Antigravity CLI

```bash
# Clone the original CLI
git clone https://github.com/michaelw9999/antigravity-cli.git
cd antigravity-cli

# Install dependencies
pip install pytz

# Make executable
chmod +x antigravity-cli.py
sudo ln -s $(pwd)/antigravity-cli.py /usr/local/bin/antigravity-cli
```

### 2. Install This Skill

For **Hermes Agent**:
```bash
# Copy to Hermes skills directory
cp -r . ~/.hermes/skills/autonomous-ai-agents/antigravity-cli/
```

For **standalone use**:
```bash
# Use the scripts directly
./scripts/setup.sh
```

### 3. Verify Installation

```bash
# List tasks (requires Antigravity to have been used at least once)
antigravity-cli list-tasks

# Or use the Python wrapper
python scripts/antigravity_wrapper.py
```

## Features

### Task Management

```bash
# List all tasks
antigravity-cli list-tasks

# Show task details (by index or GUID)
antigravity-cli show-task 1
antigravity-cli show-task 2e0378d5-d3cb-4ffd-b3a1-89b853374080

# Check task status
antigravity-cli task-status <GUID>

# Create new task
antigravity-cli new-task "Implement Feature X"
```

### Artifact Versioning

```bash
# View latest version
antigravity-cli show-version <GUID> implementation_plan

# View specific version
antigravity-cli show-version <GUID> walkthrough 5

# Recover backup
antigravity-cli get-backup-file \
  --artifacttype implementation_plan \
  --primarytask 1 \
  --version 2
```

### Python Integration

```python
from scripts.antigravity_wrapper import AntigravityCLI

cli = AntigravityCLI()

# List tasks
tasks = cli.list_tasks()
for task in tasks:
    print(f"{task['name']} (v{task['version']})")

# Get task status
status = cli.task_status(tasks[0]['guid'])
print(f"Completed: {len(status['completed'])}")
print(f"In Progress: {len(status['in_progress'])}")
print(f"Todo: {len(status['todo'])}")

# Create new task
guid = cli.new_task("New Feature")
cli.update_task_status(guid, 0, "in-progress")
```

## Use Cases

### 1. Sync with Kanban/Project Management

Automatically sync Antigravity tasks to your project management tool:

```python
from scripts.antigravity_wrapper import AntigravityCLI

cli = AntigravityCLI()
tasks = cli.list_tasks()

for task in tasks:
    status = cli.task_status(task['guid'])
    
    # Calculate progress
    total = len(status['completed']) + len(status['in_progress']) + len(status['todo'])
    progress = len(status['completed']) / total * 100 if total > 0 else 0
    
    # Sync to your system
    # kanban.create_card(title=task['name'], progress=progress)
```

### 2. Automated Backups

```bash
#!/bin/bash
# Daily backup script

BACKUP_DIR="$HOME/antigravity-backups/$(date +%Y%m%d)"
mkdir -p "$BACKUP_DIR"

antigravity-cli list-tasks | grep "GUID:" | while read -r line; do
    guid=$(echo "$line" | grep -oP 'GUID: \K[a-f0-9-]+')
    cp -r "$HOME/.gemini/antigravity/brain/$guid" "$BACKUP_DIR/"
done
```

### 3. Progress Monitoring

```python
import subprocess
import time

def monitor_task(guid: str):
    while True:
        result = subprocess.run(
            ["antigravity-cli", "task-status", guid],
            capture_output=True,
            text=True
        )
        
        print(f"\n=== Status at {time.strftime('%H:%M:%S')} ===")
        print(result.stdout)
        
        if "Todo List:" not in result.stdout:
            print("\n✓ All tasks completed!")
            break
        
        time.sleep(300)  # Check every 5 minutes
```

### 4. Integration with Anything-CLI

Add to `~/.anything-cli/config.yaml`:

```yaml
tools:
  antigravity:
    command: "antigravity-cli"
    description: "Interact with Antigravity task artifacts"
    subcommands:
      list: "list-tasks"
      show: "show-task {task_id}"
      status: "task-status {task_id}"
```

Then use:
```bash
anything antigravity list
anything antigravity show 1
```

## File Structure

```
.
├── README.md                          # This file
├── SKILL.md                           # Detailed skill documentation
├── scripts/
│   ├── setup.sh                       # Automated installation
│   ├── antigravity_wrapper.py         # Python wrapper for CLI
│   └── integration_examples.py        # 6 integration examples
└── references/
    └── quick_reference.md             # Command reference
```

## Artifact Structure

Antigravity stores tasks in `~/.gemini/antigravity/brain/<GUID>/`:

```
<GUID>/
├── task.md                            # Task checklist
├── task.md.metadata.json              # Metadata (version, date, summary)
├── implementation_plan.md             # Implementation plan
├── implementation_plan.md.metadata.json
├── walkthrough.md                     # Documentation
├── walkthrough.md.metadata.json
├── *.md.resolved.N                    # Versioned backups
└── *.md.resolved.N.metadata.json      # Backup metadata
```

## Requirements

- Python 3.6+
- `pytz` library
- [Antigravity CLI](https://github.com/michaelw9999/antigravity-cli)
- Google Gemini Code Assist (Antigravity) installed and used at least once

## Installation

### Option 1: Automated Setup

```bash
bash scripts/setup.sh
```

### Option 2: Manual Setup

```bash
# 1. Install Antigravity CLI
git clone https://github.com/michaelw9999/antigravity-cli.git
cd antigravity-cli
pip install pytz
chmod +x antigravity-cli.py
sudo ln -s $(pwd)/antigravity-cli.py /usr/local/bin/antigravity-cli

# 2. Verify
antigravity-cli list-tasks
```

## Examples

See `scripts/integration_examples.py` for 6 complete examples:

1. **List and Filter Tasks** — Filter by version, date, etc.
2. **Sync with Kanban** — Automatic synchronization
3. **Backup Artifacts** — Save all artifacts to disk
4. **Monitor Progress** — Real-time progress tracking
5. **Create Tasks Programmatically** — Automated task creation
6. **Compare Versions** — Diff between artifact versions

Run examples:
```bash
python scripts/integration_examples.py
```

## Troubleshooting

### "No module named 'pytz'"
```bash
pip install pytz
```

### "Antigravity brain directory not found"
The directory `~/.gemini/antigravity/brain/` is created by Antigravity. Use Google Gemini Code Assist at least once to initialize it.

### "Task not found"
Verify the GUID or use numeric index (1-based):
```bash
antigravity-cli list-tasks
antigravity-cli show-task 1
```

## Contributing

This is a skill/integration layer for the [Antigravity CLI](https://github.com/michaelw9999/antigravity-cli). For CLI issues, please report to the original repository.

For skill improvements:
1. Fork this repository
2. Create a feature branch
3. Submit a pull request

## License

MIT License - see LICENSE file for details

## Disclaimer

⚠️ **This project is unofficial and not associated with Google in any way.**

"Antigravity" and "Gemini" are trademarks of Google LLC. This tool interacts with local files created by Google's products but does not connect to Google's APIs or services.

## Credits

- **Antigravity CLI**: [michaelw9999/antigravity-cli](https://github.com/michaelw9999/antigravity-cli)
- **Hermes Agent**: AI agent framework for autonomous task execution
- **Skill Author**: Created for Hermes Agent integration

## Links

- [Antigravity CLI Repository](https://github.com/michaelw9999/antigravity-cli)
- [Google Gemini Code Assist](https://cloud.google.com/gemini/docs/code-assist)
- [Hermes Agent](https://hermes-agent.nousresearch.com)
- [Anything-CLI](https://github.com/kevinschaich/anything-cli)

---

**Made with ❤️ for AI agent automation**
