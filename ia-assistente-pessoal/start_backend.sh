#!/bin/bash

# Script para iniciar o backend Python

echo "🚀 Iniciando Backend Python..."
echo "================================"

# Verificar se está no diretório correto
if [ ! -f "backend/main.py" ]; then
    echo "❌ Erro: Arquivo backend/main.py não encontrado"
    echo "Execute este script a partir do diretório raiz do projeto"
    exit 1
fi

# Verificar se as dependências estão instaladas
echo "✓ Verificando dependências..."
python3 -c "import fastapi, langchain, chromadb, playwright" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Dependências não instaladas"
    echo "Execute: pip3 install -r requirements.txt"
    exit 1
fi

echo "✓ Dependências OK"

# Criar diretórios necessários
mkdir -p data/chroma_db data/browser_profile

# Iniciar o servidor FastAPI
echo "✓ Iniciando servidor FastAPI na porta 8000..."
echo "✓ Acesse: http://localhost:8000/docs"
echo ""

python3 -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
