#!/usr/bin/env python3
"""
Exemplos de integração do Antigravity CLI com Hermes Agent.
"""

import sys
from pathlib import Path

# Adiciona o wrapper ao path
sys.path.insert(0, str(Path(__file__).parent))

from antigravity_wrapper import AntigravityCLI


def exemplo_1_listar_e_filtrar():
    """Lista tarefas e filtra por critérios."""
    print("\n📋 Exemplo 1: Listar e Filtrar Tarefas")
    print("=" * 60)
    
    cli = AntigravityCLI()
    tasks = cli.list_tasks()
    
    print(f"\n✓ {len(tasks)} tarefas encontradas\n")
    
    # Filtra tarefas recentes (versão >= 2)
    recent = [t for t in tasks if t["version"] >= 2]
    
    print(f"Tarefas recentes (version >= 2): {len(recent)}")
    for task in recent:
        print(f"  [{task['index']}] {task['name']} (v{task['version']})")


def exemplo_2_sincronizar_com_kanban():
    """Sincroniza tarefas do Antigravity para Hermes Kanban."""
    print("\n🔄 Exemplo 2: Sincronizar com Kanban")
    print("=" * 60)
    
    cli = AntigravityCLI()
    tasks = cli.list_tasks()
    
    for task in tasks:
        # Busca status
        status = cli.task_status(task["guid"])
        
        # Calcula progresso
        total = (
            len(status["completed"]) +
            len(status["in_progress"]) +
            len(status["todo"])
        )
        completed = len(status["completed"])
        progress = (completed / total * 100) if total > 0 else 0
        
        print(f"\n{task['name']}")
        print(f"  Progresso: {progress:.0f}% ({completed}/{total})")
        print(f"  Status: {len(status['in_progress'])} em progresso, {len(status['todo'])} pendentes")
        
        # Aqui você poderia criar/atualizar card no Kanban
        # kanban_create_task(
        #     title=task['name'],
        #     description=f"Antigravity task {task['guid']}",
        #     progress=progress
        # )


def exemplo_3_backup_artifacts():
    """Faz backup de todos os artifacts de uma tarefa."""
    print("\n💾 Exemplo 3: Backup de Artifacts")
    print("=" * 60)
    
    cli = AntigravityCLI()
    tasks = cli.list_tasks()
    
    if not tasks:
        print("Nenhuma tarefa encontrada.")
        return
    
    # Backup da primeira tarefa
    task = tasks[0]
    print(f"\nBackup da tarefa: {task['name']}")
    print(f"GUID: {task['guid']}\n")
    
    backup_dir = Path(f"./antigravity-backup-{task['guid'][:8]}")
    backup_dir.mkdir(exist_ok=True)
    
    # Salva artifacts principais
    for artifact in ["task", "implementation_plan", "walkthrough"]:
        try:
            content = cli.show_version(task["guid"], artifact)
            
            output_file = backup_dir / f"{artifact}.md"
            output_file.write_text(content)
            
            print(f"✓ Saved {artifact}.md")
        except Exception as e:
            print(f"⚠️  Skipped {artifact}: {e}")
    
    print(f"\n✓ Backup salvo em: {backup_dir}")


def exemplo_4_monitorar_progresso():
    """Monitora progresso de todas as tarefas."""
    print("\n📊 Exemplo 4: Monitorar Progresso")
    print("=" * 60)
    
    cli = AntigravityCLI()
    tasks = cli.list_tasks()
    
    print("\nResumo de Progresso:\n")
    
    for task in tasks:
        status = cli.task_status(task["guid"])
        
        total = (
            len(status["completed"]) +
            len(status["in_progress"]) +
            len(status["todo"])
        )
        
        if total == 0:
            continue
        
        completed = len(status["completed"])
        progress = completed / total * 100
        
        # Barra de progresso visual
        bar_length = 20
        filled = int(bar_length * completed / total)
        bar = "█" * filled + "░" * (bar_length - filled)
        
        print(f"{task['name'][:40]:40} [{bar}] {progress:.0f}%")


def exemplo_5_criar_tarefa_programaticamente():
    """Cria nova tarefa e adiciona subtasks."""
    print("\n🆕 Exemplo 5: Criar Tarefa Programaticamente")
    print("=" * 60)
    
    cli = AntigravityCLI()
    
    # Cria nova tarefa
    task_name = "Implement Feature X"
    print(f"\nCriando tarefa: {task_name}")
    
    guid = cli.new_task(task_name)
    print(f"✓ Tarefa criada: {guid}")
    
    # Atualiza primeira subtask para in-progress
    print("\nAtualizando status da primeira subtask...")
    cli.update_task_status(guid, 0, "in-progress")
    print("✓ Subtask 0 marcada como in-progress")
    
    # Mostra status
    print("\nStatus atual:")
    status = cli.task_status(guid)
    
    for key, items in status.items():
        if items:
            print(f"\n{key.replace('_', ' ').title()}:")
            for item in items:
                print(f"  - {item}")


def exemplo_6_comparar_versoes():
    """Compara versões de um artifact."""
    print("\n🔍 Exemplo 6: Comparar Versões")
    print("=" * 60)
    
    cli = AntigravityCLI()
    tasks = cli.list_tasks()
    
    if not tasks:
        print("Nenhuma tarefa encontrada.")
        return
    
    task = tasks[0]
    print(f"\nComparando versões de: {task['name']}")
    print(f"GUID: {task['guid']}\n")
    
    # Tenta buscar versões anteriores
    artifact = "implementation_plan"
    
    try:
        # Versão atual
        current = cli.show_version(task["guid"], artifact)
        print(f"Versão atual ({artifact}):")
        print(f"  Tamanho: {len(current)} caracteres")
        print(f"  Linhas: {len(current.splitlines())}")
        
        # Tenta versão anterior
        try:
            previous = cli.get_backup(task["guid"], artifact, 1)
            print(f"\nVersão 1 (backup):")
            print(f"  Tamanho: {len(previous)} caracteres")
            print(f"  Linhas: {len(previous.splitlines())}")
            
            # Calcula diferença
            diff = len(current) - len(previous)
            print(f"\nDiferença: {diff:+d} caracteres")
        
        except Exception:
            print("\n⚠️  Nenhuma versão anterior encontrada")
    
    except Exception as e:
        print(f"❌ Erro: {e}")


def main():
    """Menu interativo de exemplos."""
    print("\n🤖 Antigravity CLI - Exemplos de Integração")
    print("=" * 60)
    print("\n1. Listar e filtrar tarefas")
    print("2. Sincronizar com Kanban")
    print("3. Backup de artifacts")
    print("4. Monitorar progresso")
    print("5. Criar tarefa programaticamente")
    print("6. Comparar versões")
    print("0. Executar todos")
    
    choice = input("\nEscolha uma opção: ").strip()
    
    if choice == "1":
        exemplo_1_listar_e_filtrar()
    elif choice == "2":
        exemplo_2_sincronizar_com_kanban()
    elif choice == "3":
        exemplo_3_backup_artifacts()
    elif choice == "4":
        exemplo_4_monitorar_progresso()
    elif choice == "5":
        exemplo_5_criar_tarefa_programaticamente()
    elif choice == "6":
        exemplo_6_comparar_versoes()
    elif choice == "0":
        exemplo_1_listar_e_filtrar()
        exemplo_2_sincronizar_com_kanban()
        exemplo_3_backup_artifacts()
        exemplo_4_monitorar_progresso()
        exemplo_6_comparar_versoes()
    else:
        print("\n❌ Opção inválida")


if __name__ == "__main__":
    main()
