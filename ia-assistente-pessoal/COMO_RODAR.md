# 🚀 Como Rodar MIA - Assistente de IA Pessoal

## ⚡ Início Rápido (2 Terminais)

### Terminal 1: Rodar o Backend Python

```bash
cd /home/ubuntu/ia-assistente-pessoal
python3 run.py
```

Você verá:
```
🚀 Iniciando MIA - Assistente de IA Pessoal
==================================================
✓ Backend rodando em http://localhost:8000
✓ Documentação em http://localhost:8000/docs
==================================================
```

### Terminal 2: Rodar o Frontend React

```bash
cd /home/ubuntu/ia-assistente-pessoal
pnpm dev
```

Você verá:
```
  ➜  Local:   http://localhost:3000/
```

## 🌐 Acessar a Aplicação

1. Abra seu navegador
2. Vá para: **http://localhost:3000**
3. Clique em "Começar a Conversar"
4. Digite uma mensagem e pressione Enter

## ✅ Verificar se Está Funcionando

### Testar o Backend
```bash
curl http://localhost:8000/health
```

Resposta esperada:
```json
{
  "status": "ok",
  "timestamp": "2026-01-21T...",
  "memory_stats": {...},
  "browser_status": "not_initialized"
}
```

### Testar o Chat
1. Vá para http://localhost:3000/chat
2. Digite: "Olá MIA, qual é o seu nome?"
3. MIA deve responder: "Sou MIA, seu assistente de IA pessoal..."

## 📁 Estrutura de Pastas

```
ia-assistente-pessoal/
├── backend/                 # Backend Python
│   ├── main.py             # API FastAPI
│   ├── services/           # Serviços (IA, Memória, Browser)
│   ├── models/             # Modelos de dados
│   └── core/               # Configuração
├── client/                 # Frontend React
│   ├── src/
│   │   ├── pages/          # Páginas (Chat, Memory, Automation)
│   │   └── App.tsx         # Roteamento
├── data/                   # Dados persistentes
│   └── chroma_db/          # Banco de dados de memória
├── run.py                  # Script para rodar backend
└── COMO_RODAR.md          # Este arquivo
```

## 🔧 Solução de Problemas

### Erro: "Porta 8000 já está em uso"
```bash
# Encontrar processo na porta 8000
lsof -i :8000

# Matar o processo
kill -9 <PID>
```

### Erro: "Porta 3000 já está em uso"
```bash
# Encontrar processo na porta 3000
lsof -i :3000

# Matar o processo
kill -9 <PID>
```

### Erro: "Módulo não encontrado"
```bash
# Reinstalar dependências Python
pip3 install -r requirements.txt

# Reinstalar dependências Node
pnpm install
```

### Chat não responde
1. Verifique se o backend está rodando (Terminal 1)
2. Verifique se a chave GEMINI_API_KEY está configurada
3. Abra o console do navegador (F12) e veja os erros
4. Verifique os logs do backend

## 🎯 Funcionalidades

### 1. Chat com MIA
- Converse com seu assistente pessoal
- MIA se lembra de tudo que você disse
- Suporte a análise de imagens
- Busca na web integrada

### 2. Gerenciador de Memória
- Visualize conversas armazenadas
- Crie comandos persistentes
- Busque no histórico
- Delete informações quando necessário

### 3. Automação de Navegador
- Controle um navegador automaticamente
- Execute tarefas em sites
- Faça login automático com Google
- Capture screenshots

## 📝 Exemplos de Uso

### Exemplo 1: Conversar com MIA
```
Você: "Qual é a capital da França?"
MIA: "A capital da França é Paris, a maior cidade do país..."
```

### Exemplo 2: Armazenar Informação
```
Você: "Meu email é usuario@example.com"
MIA: "Informação armazenada com sucesso!"
```

### Exemplo 3: Usar Memória
```
Você: "Qual é meu email?"
MIA: "Seu email é usuario@example.com, que você me informou antes."
```

## 🔐 Variáveis de Ambiente

As seguintes variáveis já estão configuradas:
- `GEMINI_API_KEY` - Chave da API Google Gemini
- `GOOGLE_EMAIL` - Email da conta Google
- `GOOGLE_PASSWORD` - Senha da conta Google

## 📞 Suporte

Se tiver problemas:
1. Verifique os logs em ambos os terminais
2. Abra o console do navegador (F12)
3. Verifique a documentação da API em http://localhost:8000/docs

## 🎉 Pronto!

Agora você tem um assistente de IA pessoal completo funcionando localmente!

**MIA está pronta para ajudar! 🤖**
