# IA Assistente Pessoal - Guia de Configuração

## 📋 Visão Geral

Este é um assistente de IA completo e funcional com:
- **Memória Persistente**: ChromaDB com busca semântica
- **IA Avançada**: Google Gemini com LangChain
- **Automação**: Playwright com login Google automático
- **Interface Web**: React com chat em tempo real
- **API Backend**: FastAPI com múltiplos endpoints

## 🚀 Instalação Rápida

### 1. Instalar Dependências Python

```bash
# Já instaladas, mas se precisar reinstalar:
sudo pip3 install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

As seguintes variáveis já foram configuradas no sistema:
- `GEMINI_API_KEY` - Chave da API Google Gemini
- `GOOGLE_EMAIL` - Email da conta Google
- `GOOGLE_PASSWORD` - Senha da conta Google
- `SECRET_KEY` - Chave secreta da aplicação

## 📁 Estrutura do Projeto

```
ia-assistente-pessoal/
├── backend/                    # Backend Python
│   ├── core/
│   │   └── config.py          # Configurações
│   ├── services/
│   │   ├── memory_service.py  # ChromaDB e memória
│   │   ├── ai_service.py      # Gemini + LangChain
│   │   └── browser_automation.py # Playwright
│   ├── models/
│   │   └── schemas.py         # Modelos Pydantic
│   └── main.py                # API FastAPI
├── client/                     # Frontend React
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Chat.tsx       # Chat com IA
│   │   │   ├── Memory.tsx     # Gerenciador de memória
│   │   │   ├── Automation.tsx # Automação de navegador
│   │   │   └── Home.tsx       # Página inicial
│   │   └── App.tsx            # Roteamento
├── data/                       # Dados persistentes
│   ├── chroma_db/             # Banco de dados de vetores
│   └── browser_profile/       # Perfil do navegador
├── requirements.txt           # Dependências Python
└── start_backend.sh          # Script para iniciar backend
```

## 🎯 Como Usar

### Opção 1: Iniciar Tudo (Recomendado)

```bash
# Terminal 1: Iniciar Backend Python
chmod +x start_backend.sh
./start_backend.sh

# Terminal 2: Iniciar Frontend React (já deve estar rodando em http://localhost:3000)
# O frontend já está configurado e rodando
```

### Opção 2: Iniciar Manualmente

```bash
# Backend
cd /home/ubuntu/ia-assistente-pessoal
python3 -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

# Frontend (em outro terminal)
# Já está rodando em http://localhost:3000
```

## 🔌 Endpoints da API

### Chat
- `POST /api/message` - Enviar mensagem
- `WS /ws/chat` - WebSocket para chat em tempo real

### Memória
- `GET /api/memory/stats` - Estatísticas
- `POST /api/memory/search` - Buscar na memória
- `DELETE /api/memory/{item_id}` - Deletar item
- `POST /api/memory/clear` - Limpar coleção

### Comandos Persistentes
- `POST /api/commands` - Criar comando
- `GET /api/commands` - Listar comandos
- `PUT /api/commands/{command_id}` - Atualizar status

### Automação de Navegador
- `POST /api/browser/initialize` - Inicializar navegador
- `POST /api/browser/login-google` - Login Google
- `POST /api/browser/automate` - Executar ação
- `GET /api/browser/history` - Histórico
- `POST /api/browser/close` - Fechar navegador

### Análise de Imagem
- `POST /api/analyze-image` - Analisar imagem
- `POST /api/upload-image` - Upload de imagem

## 🎨 Interface Web

### Páginas Disponíveis

1. **Home** (`/`)
   - Página inicial com visão geral
   - Links para todas as funcionalidades

2. **Chat** (`/chat`)
   - Interface de chat em tempo real
   - Suporte a imagens
   - Histórico de conversas

3. **Memória** (`/memory`)
   - Busca na memória persistente
   - Gerenciamento de comandos persistentes
   - Estatísticas de armazenamento

4. **Automação** (`/automation`)
   - Controle de navegador
   - Execução de tarefas automáticas
   - Histórico de automações

## 🔐 Segurança

- Credenciais armazenadas com segurança no sistema
- Perfil de navegador persistente para manter login
- CORS configurado para localhost
- API protegida com validação de entrada

## 📊 Funcionalidades Detalhadas

### Memória Persistente (ChromaDB)

A memória funciona em 3 coleções:

1. **Conversas** - Histórico de mensagens com busca semântica
2. **Comandos Persistentes** - Instruções que devem ser lembradas
3. **Contexto** - Informações importantes do usuário

Cada item pode ser:
- Armazenado automaticamente
- Buscado por similaridade semântica
- Editado ou deletado manualmente

### IA com LangChain

O agente de IA tem acesso a:
- **Busca na Memória** - Recuperar contexto relevante
- **Análise de Imagens** - Visão com Gemini
- **Armazenamento** - Guardar informações
- **Comandos** - Acessar instruções ativas

### Automação de Navegador

Com Playwright você pode:
- Navegar para URLs
- Preencher formulários
- Clicar em elementos
- Extrair texto
- Capturar screenshots
- Executar JavaScript
- Aguardar elementos

Tudo com login Google persistente!

## 🐛 Troubleshooting

### Erro: "Navegador não inicializa"
```bash
# Instalar dependências do Playwright
python3 -m playwright install chromium
```

### Erro: "ChromaDB não conecta"
```bash
# Verificar permissões da pasta data
chmod -R 755 data/
```

### Erro: "API key inválida"
```bash
# Verificar se as variáveis de ambiente estão configuradas
echo $GEMINI_API_KEY
```

## 📝 Exemplos de Uso

### 1. Conversar com o Assistente

```
Você: "Qual é a capital da França?"
IA: "A capital da França é Paris..."
```

### 2. Armazenar Informação

```
Você: "Meu email é usuario@example.com"
IA: "Informação armazenada com sucesso!"
```

### 3. Automatizar Tarefa

1. Ir para aba "Automação"
2. Clicar "Inicializar Navegador"
3. Clicar "Login Google"
4. Selecionar ação (ex: "Navegar para URL")
5. Fornecer parâmetros
6. Clicar "Executar"

## 🚀 Próximas Melhorias

- [ ] Integração com WhatsApp
- [ ] Suporte a múltiplos usuários
- [ ] Dashboard de analytics
- [ ] Agendamento de tarefas
- [ ] Integração com APIs externas
- [ ] Modo offline com sincronização

## 📞 Suporte

Para problemas ou dúvidas:
1. Verifique os logs em `.manus-logs/`
2. Consulte a documentação da API em `http://localhost:8000/docs`
3. Verifique o console do navegador (F12)

## 📄 Licença

Este projeto é de código aberto e pode ser modificado livremente.

---

**Desenvolvido com ❤️ usando Python, React, LangChain e Playwright**
