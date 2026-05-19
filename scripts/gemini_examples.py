#!/usr/bin/env python3
"""
Exemplos práticos de uso do Gemini CLI Wrapper.
Demonstra como trocar modelos, enviar prompts, ver edits e gerenciar sessões.
"""

import sys
from pathlib import Path

# Adiciona o wrapper ao path
sys.path.insert(0, str(Path(__file__).parent))

from gemini_wrapper import GeminiCLI


def exemplo_1_trocar_modelo():
    """Demonstra como trocar entre diferentes modelos."""
    print("\n🔄 Exemplo 1: Trocar Modelo")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    # Lista modelos disponíveis
    print("\nModelos disponíveis:")
    for model in cli.list_models():
        print(f"  • {model}")
    
    # Testa com diferentes modelos
    prompt = "Explique em uma frase o que é recursão."
    
    print("\n--- Usando gemini-2.0-flash-exp ---")
    response = cli.prompt(prompt, model="gemini-2.0-flash-exp")
    print(response)
    
    print("\n--- Usando gemini-1.5-flash ---")
    response = cli.prompt(prompt, model="gemini-1.5-flash")
    print(response)


def exemplo_2_enviar_prompts():
    """Demonstra diferentes formas de enviar prompts."""
    print("\n💬 Exemplo 2: Enviar Prompts")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    # Prompt simples
    print("\n1. Prompt simples:")
    response = cli.prompt("Qual é a capital do Brasil?")
    print(response)
    
    # Prompt com auto-aprovação de edits
    print("\n2. Modo auto-edit (aprova edits automaticamente):")
    response = cli.auto_edit_mode(
        "Crie um arquivo hello.py que imprime 'Hello, World!'"
    )
    print(response)
    
    # Modo plan (apenas planejamento, sem executar)
    print("\n3. Modo plan (apenas planejamento):")
    plan = cli.plan_mode(
        "Refatore o código em src/ para usar async/await"
    )
    print(plan)


def exemplo_3_gerenciar_sessoes():
    """Demonstra como gerenciar sessões."""
    print("\n📋 Exemplo 3: Gerenciar Sessões")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    # Lista sessões disponíveis
    print("\nSessões disponíveis:")
    sessions = cli.list_sessions()
    print(sessions)
    
    # Resume última sessão (se existir)
    print("\nPara resumir a última sessão:")
    print("  cli.resume_session('latest')")
    
    # Ou resume sessão específica
    print("\nPara resumir sessão #5:")
    print("  cli.resume_session(5)")


def exemplo_4_modo_interativo():
    """Demonstra modo interativo."""
    print("\n🎮 Exemplo 4: Modo Interativo")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    print("\nIniciando sessão interativa com prompt inicial...")
    print("(Pressione Ctrl+C para sair)\n")
    
    # Inicia modo interativo com prompt inicial
    try:
        cli.interactive(
            initial_prompt="Olá! Vamos trabalhar em um projeto Python.",
            model="gemini-2.0-flash-exp"
        )
    except KeyboardInterrupt:
        print("\n\n✓ Sessão interativa encerrada")


def exemplo_5_gerenciar_skills():
    """Demonstra gerenciamento de skills."""
    print("\n🎯 Exemplo 5: Gerenciar Skills")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    # Lista skills disponíveis
    print("\nSkills disponíveis:")
    skills = cli.list_skills()
    print(skills)
    
    # Adicionar skill (exemplo)
    print("\nPara adicionar uma skill:")
    print("  cli.add_skill('/path/to/skill')")
    
    # Remover skill
    print("\nPara remover uma skill:")
    print("  cli.remove_skill('skill-name')")


def exemplo_6_gerenciar_mcp():
    """Demonstra gerenciamento de servidores MCP."""
    print("\n🔌 Exemplo 6: Gerenciar MCP Servers")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    # Lista servidores MCP
    print("\nServidores MCP configurados:")
    servers = cli.list_mcp_servers()
    print(servers)
    
    # Adicionar servidor MCP (exemplo)
    print("\nPara adicionar servidor MCP:")
    print("  cli.add_mcp_server(")
    print("      name='filesystem',")
    print("      command='npx',")
    print("      args=['-y', '@modelcontextprotocol/server-filesystem', '/path']")
    print("  )")


def exemplo_7_output_formats():
    """Demonstra diferentes formatos de output."""
    print("\n📄 Exemplo 7: Formatos de Output")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    prompt = "Liste 3 linguagens de programação populares"
    
    # Output texto (padrão)
    print("\n1. Formato texto:")
    response = cli.prompt(prompt, output_format="text")
    print(response)
    
    # Output JSON
    print("\n2. Formato JSON:")
    response = cli.prompt(prompt, output_format="json")
    print(response)


def exemplo_8_com_policy():
    """Demonstra uso de policy files."""
    print("\n📜 Exemplo 8: Policy Files")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    # Cria policy file de exemplo
    policy_content = """
# Policy Example
# Restringe ações do agente

allow:
  - read_file
  - write_file
  
deny:
  - execute_command
  - network_request
"""
    
    policy_path = Path("/tmp/gemini_policy.txt")
    policy_path.write_text(policy_content)
    
    print(f"\nPolicy criado em: {policy_path}")
    print(policy_content)
    
    print("\nUsando policy:")
    response = cli.with_policy(
        prompt="Liste os arquivos no diretório atual",
        policy_files=[str(policy_path)]
    )
    print(response)


def exemplo_9_workflow_completo():
    """Demonstra workflow completo de desenvolvimento."""
    print("\n🚀 Exemplo 9: Workflow Completo")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    print("\n1. Planejamento (modo plan):")
    plan = cli.plan_mode(
        "Crie uma API REST simples em Python com FastAPI",
        model="gemini-2.0-flash-exp"
    )
    print(plan[:500] + "..." if len(plan) > 500 else plan)
    
    print("\n2. Implementação (modo auto-edit):")
    print("(Aprovaria edits automaticamente)")
    # response = cli.auto_edit_mode(
    #     "Implemente o plano acima",
    #     model="gemini-2.0-flash-exp"
    # )
    
    print("\n3. Review (modo interativo):")
    print("(Iniciaria sessão interativa para review)")
    # cli.interactive(
    #     initial_prompt="Revise o código criado",
    #     model="gemini-2.0-flash-exp"
    # )


def exemplo_10_comparar_modelos():
    """Compara respostas de diferentes modelos."""
    print("\n⚖️  Exemplo 10: Comparar Modelos")
    print("=" * 60)
    
    cli = GeminiCLI()
    
    prompt = "Escreva uma função Python para calcular fibonacci"
    
    models = [
        "gemini-2.0-flash-exp",
        "gemini-1.5-flash",
    ]
    
    for model in models:
        print(f"\n--- {model} ---")
        response = cli.prompt(prompt, model=model)
        print(response[:300] + "..." if len(response) > 300 else response)


def main():
    """Menu interativo de exemplos."""
    print("\n🤖 Gemini CLI Wrapper - Exemplos Práticos")
    print("=" * 60)
    print("\n1. Trocar modelo")
    print("2. Enviar prompts (simples, auto-edit, plan)")
    print("3. Gerenciar sessões")
    print("4. Modo interativo")
    print("5. Gerenciar skills")
    print("6. Gerenciar MCP servers")
    print("7. Formatos de output")
    print("8. Policy files")
    print("9. Workflow completo")
    print("10. Comparar modelos")
    print("0. Executar todos (exceto interativo)")
    
    choice = input("\nEscolha uma opção: ").strip()
    
    if choice == "1":
        exemplo_1_trocar_modelo()
    elif choice == "2":
        exemplo_2_enviar_prompts()
    elif choice == "3":
        exemplo_3_gerenciar_sessoes()
    elif choice == "4":
        exemplo_4_modo_interativo()
    elif choice == "5":
        exemplo_5_gerenciar_skills()
    elif choice == "6":
        exemplo_6_gerenciar_mcp()
    elif choice == "7":
        exemplo_7_output_formats()
    elif choice == "8":
        exemplo_8_com_policy()
    elif choice == "9":
        exemplo_9_workflow_completo()
    elif choice == "10":
        exemplo_10_comparar_modelos()
    elif choice == "0":
        exemplo_1_trocar_modelo()
        exemplo_2_enviar_prompts()
        exemplo_3_gerenciar_sessoes()
        exemplo_5_gerenciar_skills()
        exemplo_6_gerenciar_mcp()
        exemplo_7_output_formats()
        exemplo_9_workflow_completo()
        exemplo_10_comparar_modelos()
    else:
        print("\n❌ Opção inválida")


if __name__ == "__main__":
    main()
