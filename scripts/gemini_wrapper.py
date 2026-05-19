#!/usr/bin/env python3
"""
Wrapper completo para Gemini CLI - permite interação programática com o Gemini Code Assist.
"""

import subprocess
import json
import os
from pathlib import Path
from typing import List, Dict, Optional, Union


class GeminiCLI:
    """Wrapper Python para gemini CLI (Google Gemini Code Assist)"""
    
    def __init__(self, cli_path: str = "gemini", workdir: Optional[str] = None):
        self.cli_path = cli_path
        self.workdir = workdir or os.getcwd()
        self._verify_cli()
    
    def _verify_cli(self):
        """Verifica se o Gemini CLI está disponível."""
        try:
            subprocess.run(
                [self.cli_path, "--version"],
                capture_output=True,
                check=True
            )
        except (subprocess.CalledProcessError, FileNotFoundError):
            raise RuntimeError(
                f"Gemini CLI não encontrado: {self.cli_path}\n"
                "Instale: npm install -g @google/generative-ai-cli"
            )
    
    def _run(self, *args, input_text: Optional[str] = None, 
             capture_output: bool = True) -> subprocess.CompletedProcess:
        """Executa comando gemini."""
        cmd = [self.cli_path] + list(args)
        
        return subprocess.run(
            cmd,
            input=input_text,
            text=True,
            capture_output=capture_output,
            cwd=self.workdir
        )
    
    def prompt(self, text: str, model: Optional[str] = None, 
               yolo: bool = False, approval_mode: Optional[str] = None,
               output_format: str = "text") -> str:
        """Envia prompt para o Gemini (modo headless).
        
        Args:
            text: Prompt a enviar
            model: Modelo a usar (ex: "gemini-2.0-flash-exp")
            yolo: Auto-aprovar todas as ações
            approval_mode: default, auto_edit, yolo, ou plan
            output_format: text, json, ou stream-json
        
        Returns:
            Resposta do modelo
        """
        args = ["--prompt", text, "--output-format", output_format]
        
        if model:
            args.extend(["--model", model])
        
        if yolo:
            args.append("--yolo")
        
        if approval_mode:
            args.extend(["--approval-mode", approval_mode])
        
        result = self._run(*args)
        return result.stdout
    
    def interactive(self, initial_prompt: Optional[str] = None,
                   model: Optional[str] = None,
                   yolo: bool = False) -> None:
        """Inicia sessão interativa do Gemini.
        
        Args:
            initial_prompt: Prompt inicial (opcional)
            model: Modelo a usar
            yolo: Auto-aprovar todas as ações
        """
        args = []
        
        if initial_prompt:
            args.extend(["--prompt-interactive", initial_prompt])
        
        if model:
            args.extend(["--model", model])
        
        if yolo:
            args.append("--yolo")
        
        # Modo interativo - não captura output
        self._run(*args, capture_output=False)
    
    def list_models(self) -> List[str]:
        """Lista modelos disponíveis.
        
        Returns:
            Lista de nomes de modelos
        """
        # O Gemini CLI não tem comando direto para listar modelos
        # Modelos conhecidos do Gemini:
        return [
            "gemini-2.0-flash-exp",
            "gemini-1.5-pro",
            "gemini-1.5-flash",
            "gemini-1.5-flash-8b",
        ]
    
    def list_sessions(self) -> str:
        """Lista sessões disponíveis.
        
        Returns:
            Output com lista de sessões
        """
        result = self._run("--list-sessions")
        return result.stdout
    
    def resume_session(self, session: Union[str, int]) -> None:
        """Resume uma sessão anterior.
        
        Args:
            session: "latest" ou número da sessão
        """
        self._run("--resume", str(session), capture_output=False)
    
    def delete_session(self, session: int) -> None:
        """Deleta uma sessão.
        
        Args:
            session: Número da sessão
        """
        self._run("--delete-session", str(session))
    
    # === Skills Management ===
    
    def list_skills(self) -> str:
        """Lista skills disponíveis."""
        result = self._run("skills", "list")
        return result.stdout
    
    def add_skill(self, skill_path: str) -> None:
        """Adiciona uma skill.
        
        Args:
            skill_path: Caminho para o diretório da skill
        """
        self._run("skills", "add", skill_path)
    
    def remove_skill(self, skill_name: str) -> None:
        """Remove uma skill.
        
        Args:
            skill_name: Nome da skill
        """
        self._run("skills", "remove", skill_name)
    
    # === MCP Servers Management ===
    
    def list_mcp_servers(self) -> str:
        """Lista servidores MCP configurados."""
        result = self._run("mcp", "list")
        return result.stdout
    
    def add_mcp_server(self, name: str, command: str, args: Optional[List[str]] = None) -> None:
        """Adiciona servidor MCP.
        
        Args:
            name: Nome do servidor
            command: Comando para executar
            args: Argumentos do comando
        """
        config = {
            "command": command,
            "args": args or []
        }
        
        # O Gemini CLI usa arquivo de config para MCP
        # Precisaria editar ~/.gemini/mcp.json
        mcp_config_path = Path.home() / ".gemini" / "mcp.json"
        
        if mcp_config_path.exists():
            with open(mcp_config_path) as f:
                mcp_config = json.load(f)
        else:
            mcp_config = {"mcpServers": {}}
        
        mcp_config["mcpServers"][name] = config
        
        with open(mcp_config_path, "w") as f:
            json.dump(mcp_config, f, indent=2)
    
    # === Extensions Management ===
    
    def list_extensions(self) -> str:
        """Lista extensões disponíveis."""
        result = self._run("--list-extensions")
        return result.stdout
    
    def run_with_extensions(self, prompt: str, extensions: List[str],
                           model: Optional[str] = None) -> str:
        """Executa prompt com extensões específicas.
        
        Args:
            prompt: Prompt a enviar
            extensions: Lista de extensões a usar
            model: Modelo a usar
        
        Returns:
            Resposta do modelo
        """
        args = ["--prompt", prompt]
        
        for ext in extensions:
            args.extend(["--extensions", ext])
        
        if model:
            args.extend(["--model", model])
        
        result = self._run(*args)
        return result.stdout
    
    # === Advanced Features ===
    
    def plan_mode(self, prompt: str, model: Optional[str] = None) -> str:
        """Executa em modo plan (read-only, sem executar ações).
        
        Args:
            prompt: Prompt a enviar
            model: Modelo a usar
        
        Returns:
            Plano gerado
        """
        args = ["--prompt", prompt, "--approval-mode", "plan"]
        
        if model:
            args.extend(["--model", model])
        
        result = self._run(*args)
        return result.stdout
    
    def auto_edit_mode(self, prompt: str, model: Optional[str] = None) -> str:
        """Executa com auto-aprovação de edits (mas não outras ações).
        
        Args:
            prompt: Prompt a enviar
            model: Modelo a usar
        
        Returns:
            Resposta do modelo
        """
        args = ["--prompt", prompt, "--approval-mode", "auto_edit"]
        
        if model:
            args.extend(["--model", model])
        
        result = self._run(*args)
        return result.stdout
    
    def with_policy(self, prompt: str, policy_files: List[str],
                   model: Optional[str] = None) -> str:
        """Executa com arquivos de policy customizados.
        
        Args:
            prompt: Prompt a enviar
            policy_files: Lista de arquivos/diretórios de policy
            model: Modelo a usar
        
        Returns:
            Resposta do modelo
        """
        args = ["--prompt", prompt]
        
        for policy in policy_files:
            args.extend(["--policy", policy])
        
        if model:
            args.extend(["--model", model])
        
        result = self._run(*args)
        return result.stdout
    
    def acp_mode(self, model: Optional[str] = None) -> None:
        """Inicia em modo ACP (Agent Communication Protocol).
        
        Args:
            model: Modelo a usar
        """
        args = ["--acp"]
        
        if model:
            args.extend(["--model", model])
        
        self._run(*args, capture_output=False)


# Exemplo de uso
if __name__ == "__main__":
    cli = GeminiCLI()
    
    print("🤖 Gemini CLI Wrapper\n")
    
    # Lista modelos disponíveis
    print("Modelos disponíveis:")
    for model in cli.list_models():
        print(f"  - {model}")
    
    print("\n" + "="*60 + "\n")
    
    # Exemplo de prompt simples
    print("Enviando prompt de teste...\n")
    response = cli.prompt(
        "Olá! Qual é a sua versão?",
        model="gemini-2.0-flash-exp"
    )
    print(response)
    
    print("\n" + "="*60 + "\n")
    
    # Lista sessões
    print("Sessões disponíveis:")
    print(cli.list_sessions())
