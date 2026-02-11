import uuid
import json
from datetime import datetime
from typing import Optional, List, Dict, Any
from pathlib import Path
import chromadb

class MemoryService:
    """Serviço de gerenciamento de memória persistente com ChromaDB"""
    
    def __init__(self):
        """Inicializar ChromaDB com persistência local"""
        # Criar diretório de dados se não existir
        self.data_dir = Path(__file__).parent.parent.parent / "data"
        self.data_dir.mkdir(exist_ok=True)
        
        # Inicializar ChromaDB com nova API
        self.client = chromadb.PersistentClient(path=str(self.data_dir / "chroma_db"))
        
        # Coleções principais
        self.conversations_collection = self.client.get_or_create_collection(
            name="conversations",
            metadata={"hnsw:space": "cosine"}
        )
        self.commands_collection = self.client.get_or_create_collection(
            name="persistent_commands",
            metadata={"hnsw:space": "cosine"}
        )
        self.context_collection = self.client.get_or_create_collection(
            name="context",
            metadata={"hnsw:space": "cosine"}
        )
    
    def store_conversation(self, user_message: str, ai_response: str, metadata: Dict = None) -> str:
        """Armazenar conversa na memória"""
        try:
            item_id = str(uuid.uuid4())
            timestamp = datetime.now().isoformat()
            
            # Combinar mensagem e resposta para melhor busca semântica
            combined_text = f"Usuário: {user_message}\nAssistente: {ai_response}"
            
            meta = metadata or {}
            meta.update({
                "timestamp": timestamp,
                "user_message": user_message,
                "ai_response": ai_response,
                "type": "conversation"
            })
            
            self.conversations_collection.add(
                ids=[item_id],
                documents=[combined_text],
                metadatas=[meta]
            )
            
            return item_id
        except Exception as e:
            print(f"Erro ao armazenar conversa: {e}")
            return None
    
    def search_conversations(self, query: str, n_results: int = 5) -> List[Dict]:
        """Buscar conversas por similaridade semântica"""
        try:
            results = self.conversations_collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            output = []
            if results and results['documents']:
                for i, doc in enumerate(results['documents'][0]):
                    output.append({
                        "id": results['ids'][0][i] if results['ids'] else None,
                        "document": doc,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                        "distance": results['distances'][0][i] if results['distances'] else 0
                    })
            
            return output
        except Exception as e:
            print(f"Erro ao buscar conversas: {e}")
            return []
    
    def store_persistent_command(self, command: str, description: str, metadata: Dict = None) -> str:
        """Armazenar comando persistente"""
        try:
            item_id = str(uuid.uuid4())
            timestamp = datetime.now().isoformat()
            
            meta = metadata or {}
            meta.update({
                "timestamp": timestamp,
                "command": command,
                "description": description,
                "active": True,
                "type": "command"
            })
            
            combined_text = f"Comando: {command}\nDescrição: {description}"
            
            self.commands_collection.add(
                ids=[item_id],
                documents=[combined_text],
                metadatas=[meta]
            )
            
            return item_id
        except Exception as e:
            print(f"Erro ao armazenar comando: {e}")
            return None
    
    def get_all_active_commands(self) -> List[Dict]:
        """Obter todos os comandos persistentes ativos"""
        try:
            results = self.commands_collection.get()
            
            commands = []
            if results and results['documents']:
                for i, doc in enumerate(results['documents']):
                    meta = results['metadatas'][i] if results['metadatas'] else {}
                    if meta.get('active', True):
                        commands.append({
                            "id": results['ids'][i],
                            "command": meta.get('command', ''),
                            "description": meta.get('description', ''),
                            "active": meta.get('active', True),
                            "timestamp": meta.get('timestamp', '')
                        })
            
            return commands
        except Exception as e:
            print(f"Erro ao obter comandos: {e}")
            return []
    
    def search_commands(self, query: str, n_results: int = 5) -> List[Dict]:
        """Buscar comandos por similaridade"""
        try:
            results = self.commands_collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            output = []
            if results and results['documents']:
                for i, doc in enumerate(results['documents'][0]):
                    output.append({
                        "id": results['ids'][0][i] if results['ids'] else None,
                        "document": doc,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                        "distance": results['distances'][0][i] if results['distances'] else 0
                    })
            
            return output
        except Exception as e:
            print(f"Erro ao buscar comandos: {e}")
            return []
    
    def store_context(self, context: str, metadata: Dict = None) -> str:
        """Armazenar informação de contexto"""
        try:
            item_id = str(uuid.uuid4())
            timestamp = datetime.now().isoformat()
            
            meta = metadata or {}
            meta.update({
                "timestamp": timestamp,
                "type": "context"
            })
            
            self.context_collection.add(
                ids=[item_id],
                documents=[context],
                metadatas=[meta]
            )
            
            return item_id
        except Exception as e:
            print(f"Erro ao armazenar contexto: {e}")
            return None
    
    def search_context(self, query: str, n_results: int = 5) -> List[Dict]:
        """Buscar contexto por similaridade"""
        try:
            results = self.context_collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            output = []
            if results and results['documents']:
                for i, doc in enumerate(results['documents'][0]):
                    output.append({
                        "id": results['ids'][0][i] if results['ids'] else None,
                        "document": doc,
                        "metadata": results['metadatas'][0][i] if results['metadatas'] else {},
                        "distance": results['distances'][0][i] if results['distances'] else 0
                    })
            
            return output
        except Exception as e:
            print(f"Erro ao buscar contexto: {e}")
            return []
    
    def delete_item(self, item_id: str, collection: str = "conversations") -> bool:
        """Deletar item da memória"""
        try:
            if collection == "conversations":
                self.conversations_collection.delete(ids=[item_id])
            elif collection == "commands":
                self.commands_collection.delete(ids=[item_id])
            elif collection == "context":
                self.context_collection.delete(ids=[item_id])
            return True
        except Exception as e:
            print(f"Erro ao deletar item: {e}")
            return False
    
    def update_command_status(self, command_id: str, active: bool) -> bool:
        """Atualizar status de um comando"""
        try:
            # Obter o item
            result = self.commands_collection.get(ids=[command_id])
            if result and result['documents']:
                meta = result['metadatas'][0] if result['metadatas'] else {}
                meta['active'] = active
                
                self.commands_collection.update(
                    ids=[command_id],
                    documents=[result['documents'][0]],
                    metadatas=[meta]
                )
                return True
            return False
        except Exception as e:
            print(f"Erro ao atualizar comando: {e}")
            return False
    
    def clear_collection(self, collection: str = "conversations") -> bool:
        """Limpar uma coleção"""
        try:
            if collection == "conversations":
                self.client.delete_collection(name="conversations")
                self.conversations_collection = self.client.get_or_create_collection(
                    name="conversations",
                    metadata={"hnsw:space": "cosine"}
                )
            elif collection == "commands":
                self.client.delete_collection(name="persistent_commands")
                self.commands_collection = self.client.get_or_create_collection(
                    name="persistent_commands",
                    metadata={"hnsw:space": "cosine"}
                )
            elif collection == "context":
                self.client.delete_collection(name="context")
                self.context_collection = self.client.get_or_create_collection(
                    name="context",
                    metadata={"hnsw:space": "cosine"}
                )
            return True
        except Exception as e:
            print(f"Erro ao limpar coleção: {e}")
            return False
    
    def get_memory_stats(self) -> Dict:
        """Obter estatísticas de memória"""
        try:
            conv_count = self.conversations_collection.count()
            cmd_count = self.commands_collection.count()
            ctx_count = self.context_collection.count()
            
            return {
                "total_conversations": conv_count,
                "total_commands": cmd_count,
                "total_context": ctx_count,
                "total_items": conv_count + cmd_count + ctx_count
            }
        except Exception as e:
            print(f"Erro ao obter estatísticas: {e}")
            return {
                "total_conversations": 0,
                "total_commands": 0,
                "total_context": 0,
                "total_items": 0
            }

# Instância global
memory_service = MemoryService()
