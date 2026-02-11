#!/usr/bin/env python3
"""
Script para rodar o backend da IA MIA
"""
import os
import sys
import uvicorn

# Adicionar o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("🚀 Iniciando MIA - Assistente de IA Pessoal")
    print("=" * 50)
    print("✓ Backend rodando em http://localhost:8000")
    print("✓ Documentação em http://localhost:8000/docs")
    print("=" * 50)
    
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
