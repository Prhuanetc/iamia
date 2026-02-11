import os
from typing import Optional
import google.generativeai as genai
from backend.services.memory_service import memory_service

class AIService:
    """Serviço de IA com Google Gemini - MIA"""
    
    def __init__(self):
        """Inicializar Google Gemini API"""
        api_key = os.getenv("GEMINI_API_KEY", "")
        if not api_key:
            print("⚠️ AVISO: GEMINI_API_KEY não configurada!")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def chat_simple(self, user_message: str) -> str:
        """Chat simples com a IA MIA"""
        try:
            # Buscar contexto relevante da memória
            memory_context = ""
            try:
                relevant_memories = memory_service.search_conversations(user_message, n_results=3)
                if relevant_memories:
                    memory_context = "\n\nContexto relevante da memória:\n"
                    for mem in relevant_memories:
                        memory_context += f"- {mem['document'][:200]}...\n"
            except Exception as e:
                print(f"Erro ao buscar memória: {e}")
            
            # Buscar comandos persistentes ativos
            commands_context = ""
            try:
                active_commands = memory_service.get_all_active_commands()
                if active_commands:
                    commands_context = "\n\nComandos persistentes ativos:\n"
                    for cmd in active_commands:
                        commands_context += f"- {cmd['command']}: {cmd['description']}\n"
            except Exception as e:
                print(f"Erro ao buscar comandos: {e}")
            
            # Construir prompt com contexto
            system_prompt = """Você é MIA, um assistente de IA pessoal inteligente e amigável. 
Você tem memória persistente e se lembra de tudo que foi conversado antes.
Você pode executar tarefas automáticas, analisar imagens e fazer buscas na web.
Sempre seja útil, educado e direto nas respostas.
Mantenha as respostas concisas mas informativas."""
            
            full_prompt = system_prompt + memory_context + commands_context + f"\n\nUsuário: {user_message}"
            
            # Gerar resposta com Gemini
            response = self.model.generate_content(full_prompt)
            ai_response = response.text if response else "Desculpe, não consegui gerar uma resposta."
            
            # Armazenar na memória
            try:
                memory_service.store_conversation(user_message, ai_response)
            except Exception as e:
                print(f"Erro ao armazenar conversa: {e}")
            
            return ai_response
        
        except Exception as e:
            print(f"Erro no chat: {e}")
            return f"Desculpe, ocorreu um erro: {str(e)}"
    
    def analyze_image(self, image_path: str) -> str:
        """Analisar imagem com Gemini Vision"""
        try:
            import base64
            from pathlib import Path
            
            # Verificar se arquivo existe
            if not Path(image_path).exists():
                return "Arquivo de imagem não encontrado"
            
            # Ler imagem
            with open(image_path, "rb") as image_file:
                image_data = base64.standard_b64encode(image_file.read()).decode("utf-8")
            
            # Determinar tipo MIME
            ext = Path(image_path).suffix.lower()
            mime_types = {
                ".jpg": "image/jpeg",
                ".jpeg": "image/jpeg",
                ".png": "image/png",
                ".gif": "image/gif",
                ".webp": "image/webp"
            }
            mime_type = mime_types.get(ext, "image/jpeg")
            
            # Analisar com Gemini Vision
            model = genai.GenerativeModel('gemini-pro-vision')
            response = model.generate_content([
                "Analise esta imagem e descreva o que você vê em detalhes:",
                {
                    "mime_type": mime_type,
                    "data": image_data
                }
            ])
            
            return response.text if response else "Não consegui analisar a imagem"
        
        except Exception as e:
            print(f"Erro ao analisar imagem: {e}")
            return f"Erro ao analisar imagem: {str(e)}"
    
    def get_memory_context(self) -> str:
        """Obter contexto completo de memória"""
        try:
            stats = memory_service.get_memory_stats()
            commands = memory_service.get_all_active_commands()
            
            context = f"""
## Contexto de Memória

**Estatísticas:**
- Conversas armazenadas: {stats['total_conversations']}
- Comandos persistentes: {stats['total_commands']}
- Informações de contexto: {stats['total_context']}

**Comandos Ativos:**
"""
            for cmd in commands:
                context += f"- {cmd['command']}: {cmd['description']}\n"
            
            return context
        except Exception as e:
            print(f"Erro ao obter contexto: {e}")
            return "Erro ao obter contexto de memória"

# Instância global
ai_service = AIService()
