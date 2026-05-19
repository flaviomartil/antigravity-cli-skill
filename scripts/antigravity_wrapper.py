#!/usr/bin/env python3
"""
Wrapper Python para Antigravity CLI - facilita integração com outros scripts.
"""

import subprocess
import json
import re
from pathlib import Path
from typing import List, Dict, Optional


class AntigravityCLI:
    """Wrapper Python para antigravity-cli.py"""
    
    def __init__(self, cli_path: str = "antigravity-cli.py"):
        self.cli_path = cli_path
        self._verify_cli()
    
    def _verify_cli(self):
        """Verifica se o CLI está disponível."""
        try:
            subprocess.run(
                [self.cli_path, "--help"],
                capture_output=True,
                check=True
            )
        except (subprocess.CalledProcessError, FileNotFoundError):
            raise RuntimeError(
                f"Antigravity CLI não encontrado: {self.cli_path}\n"
                "Execute: bash setup.sh"
            )
    
    def _run(self, *args) -> str:
        """Executa comando e retorna output."""
        result = subprocess.run(
            [self.cli_path] + list(args),
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    
    def list_tasks(self) -> List[Dict[str, str]]:
        """Lista todas as tarefas.
        
        Returns:
            Lista de dicts com: index, name, version, date, guid
        """
        output = self._run("list-tasks")
        tasks = []
        
        # Parse: [1] Task Name (Version 3, 2026-05-18 1:23pm) GUID: xxx
        pattern = r'\[(\d+)\] (.+?) \(Version (\d+), (.+?)\) GUID: ([a-f0-9-]+)'
        
        for line in output.strip().split('\n'):
            match = re.match(pattern, line)
            if match:
                tasks.append({
                    "index": int(match.group(1)),
                    "name": match.group(2),
                    "version": int(match.group(3)),
                    "date": match.group(4),
                    "guid": match.group(5)
                })
        
        return tasks
    
    def show_task(self, task_id: str) -> str:
        """Mostra detalhes de uma tarefa.
        
        Args:
            task_id: GUID ou índice numérico (1-based)
        
        Returns:
            Conteúdo do task.md com metadata
        """
        return self._run("show-task", task_id)
    
    def task_status(self, guid: str) -> Dict[str, List[str]]:
        """Retorna status da tarefa agrupado.
        
        Args:
            guid: GUID da tarefa
        
        Returns:
            Dict com: completed, in_progress, todo
        """
        output = self._run("task-status", guid)
        
        status = {
            "completed": [],
            "in_progress": [],
            "todo": []
        }
        
        current_section = None
        
        for line in output.strip().split('\n'):
            if "Completed Tasks:" in line:
                current_section = "completed"
            elif "In-Progress Tasks:" in line:
                current_section = "in_progress"
            elif "Todo List:" in line:
                current_section = "todo"
            elif line.startswith('[') and current_section:
                # Parse: [0] Task description
                task = line.split('] ', 1)[1] if '] ' in line else line
                status[current_section].append(task)
        
        return status
    
    def show_version(self, guid: str, artifact: str, version: Optional[int] = None) -> str:
        """Mostra versão específica de um artifact.
        
        Args:
            guid: GUID da tarefa
            artifact: task, implementation_plan, ou walkthrough
            version: Número da versão (None = última)
        
        Returns:
            Conteúdo do artifact
        """
        args = ["show-version", guid, artifact]
        if version is not None:
            args.append(str(version))
        
        return self._run(*args)
    
    def new_task(self, task_name: str) -> str:
        """Cria nova tarefa.
        
        Args:
            task_name: Nome da tarefa
        
        Returns:
            GUID da tarefa criada
        """
        output = self._run("new-task", task_name)
        
        # Parse: Created new task <GUID> with name '...'
        match = re.search(r'Created new task ([a-f0-9-]+)', output)
        if match:
            return match.group(1)
        
        raise RuntimeError(f"Failed to parse task GUID from: {output}")
    
    def update_task_status(self, task_id: str, subtask_id: int, state: str):
        """Atualiza status de uma subtask.
        
        Args:
            task_id: GUID ou índice da tarefa
            subtask_id: ID da subtask
            state: completed, in-progress, ou todo
        """
        self._run(
            "update-task",
            "--primarytask", task_id,
            "--subtask", str(subtask_id),
            "--state", state
        )
    
    def write_artifact(self, task_id: str, artifact_type: str, 
                      filepath: str, summary: str):
        """Escreve artifact para uma tarefa.
        
        Args:
            task_id: GUID ou índice da tarefa
            artifact_type: task, implementation_plan, walkthrough, ou other
            filepath: Caminho do arquivo no workspace
            summary: Descrição da mudança
        """
        self._run(
            "write-artifact",
            "--artifacttype", artifact_type,
            "--primarytask", task_id,
            "--filepath", filepath,
            "--summary", summary
        )
    
    def get_backup(self, task_id: str, artifact_type: str, version: int) -> str:
        """Recupera backup de um artifact.
        
        Args:
            task_id: GUID ou índice da tarefa
            artifact_type: task, implementation_plan, walkthrough, ou other
            version: Número da versão
        
        Returns:
            Conteúdo do backup
        """
        return self._run(
            "get-backup-file",
            "--artifacttype", artifact_type,
            "--primarytask", task_id,
            "--version", str(version)
        )


# Exemplo de uso
if __name__ == "__main__":
    cli = AntigravityCLI()
    
    # Lista tarefas
    print("📋 Tarefas do Antigravity:\n")
    tasks = cli.list_tasks()
    
    for task in tasks:
        print(f"[{task['index']}] {task['name']}")
        print(f"    Version {task['version']}, {task['date']}")
        print(f"    GUID: {task['guid']}\n")
    
    # Mostra primeira tarefa se existir
    if tasks:
        print("\n📄 Detalhes da primeira tarefa:\n")
        details = cli.show_task("1")
        print(details)
        
        print("\n📊 Status:\n")
        status = cli.task_status(tasks[0]["guid"])
        
        if status["completed"]:
            print("✅ Completed:")
            for item in status["completed"]:
                print(f"  - {item}")
        
        if status["in_progress"]:
            print("\n🔄 In Progress:")
            for item in status["in_progress"]:
                print(f"  - {item}")
        
        if status["todo"]:
            print("\n📝 Todo:")
            for item in status["todo"]:
                print(f"  - {item}")
