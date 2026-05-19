#!/bin/bash
# Setup script para Antigravity CLI

set -e

INSTALL_DIR="${1:-$HOME/.local/bin}"
REPO_URL="https://github.com/michaelw9999/antigravity-cli.git"
CLONE_DIR="/tmp/antigravity-cli-install"

echo "🚀 Antigravity CLI Setup"
echo "======================="
echo ""

# 1. Verifica Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 não encontrado. Instale Python 3.6+ primeiro."
    exit 1
fi

echo "✓ Python 3 encontrado: $(python3 --version)"

# 2. Clone repositório
echo "📥 Clonando repositório..."
rm -rf "$CLONE_DIR"
git clone --depth 1 "$REPO_URL" "$CLONE_DIR"

# 3. Instala dependências
echo "📦 Instalando dependências..."
pip install --user pytz

# 4. Copia para diretório de instalação
echo "📁 Instalando em $INSTALL_DIR..."
mkdir -p "$INSTALL_DIR"
cp "$CLONE_DIR/antigravity-cli.py" "$INSTALL_DIR/"
chmod +x "$INSTALL_DIR/antigravity-cli.py"

# Cria symlink se não existir
if [ ! -L "$INSTALL_DIR/antigravity-cli" ]; then
    ln -s "$INSTALL_DIR/antigravity-cli.py" "$INSTALL_DIR/antigravity-cli"
fi

# 5. Verifica se está no PATH
if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
    echo ""
    echo "⚠️  $INSTALL_DIR não está no PATH"
    echo "   Adicione ao seu ~/.bashrc ou ~/.zshrc:"
    echo "   export PATH=\"\$PATH:$INSTALL_DIR\""
    echo ""
fi

# 6. Testa instalação
echo "🧪 Testando instalação..."
if "$INSTALL_DIR/antigravity-cli.py" --help &> /dev/null; then
    echo "✅ Antigravity CLI instalado com sucesso!"
else
    echo "❌ Erro ao testar instalação"
    exit 1
fi

# 7. Verifica diretório Antigravity
ANTIGRAVITY_DIR="$HOME/.gemini/antigravity/brain"
if [ -d "$ANTIGRAVITY_DIR" ]; then
    TASK_COUNT=$(find "$ANTIGRAVITY_DIR" -mindepth 1 -maxdepth 1 -type d | wc -l)
    echo "✓ Diretório Antigravity encontrado: $TASK_COUNT tarefas"
else
    echo "⚠️  Diretório Antigravity não encontrado: $ANTIGRAVITY_DIR"
    echo "   Use o Antigravity (Gemini Code Assist) pelo menos uma vez para criar o diretório."
fi

echo ""
echo "Uso:"
echo "  antigravity-cli list-tasks"
echo "  antigravity-cli show-task 1"
echo "  antigravity-cli task-status <GUID>"
echo ""
