from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class MessageRequest(BaseModel):
    """Modelo para requisição de mensagem"""
    message: str = Field(..., min_length=1, max_length=5000)
    image_path: Optional[str] = None
    include_memory_context: bool = True

class MessageResponse(BaseModel):
    """Modelo para resposta de mensagem"""
    response: str
    timestamp: datetime
    memory_used: bool
    conversation_id: Optional[str] = None

class PersistentCommandRequest(BaseModel):
    """Modelo para criar/atualizar comando persistente"""
    command: str = Field(..., min_length=1, max_length=500)
    description: str = Field(..., min_length=1, max_length=2000)
    active: bool = True
    metadata: Optional[Dict[str, Any]] = None

class PersistentCommandResponse(BaseModel):
    """Modelo para resposta de comando persistente"""
    id: str
    command: str
    description: str
    active: bool
    timestamp: datetime

class MemorySearchRequest(BaseModel):
    """Modelo para busca na memória"""
    query: str = Field(..., min_length=1, max_length=500)
    collection: str = "conversations"  # conversations, commands, context
    n_results: int = Field(5, ge=1, le=20)

class MemorySearchResponse(BaseModel):
    """Modelo para resposta de busca na memória"""
    results: List[Dict[str, Any]]
    query: str
    collection: str
    count: int

class MemoryStatsResponse(BaseModel):
    """Modelo para estatísticas de memória"""
    total_conversations: int
    total_commands: int
    total_context: int
    total_items: int
    storage_path: str

class BrowserAutomationRequest(BaseModel):
    """Modelo para requisição de automação de navegador"""
    action: str  # navigate, fill_form, click, extract_text, screenshot, etc
    url: Optional[str] = None
    form_data: Optional[Dict[str, str]] = None
    selector: Optional[str] = None
    script: Optional[str] = None
    parameters: Optional[Dict[str, Any]] = None

class BrowserAutomationResponse(BaseModel):
    """Modelo para resposta de automação de navegador"""
    success: bool
    action: str
    result: Optional[Any] = None
    error: Optional[str] = None
    timestamp: datetime

class ImageAnalysisRequest(BaseModel):
    """Modelo para análise de imagem"""
    image_path: str
    prompt: Optional[str] = "Descreva detalhadamente o que você vê nesta imagem"

class ImageAnalysisResponse(BaseModel):
    """Modelo para resposta de análise de imagem"""
    analysis: str
    image_path: str
    timestamp: datetime

class WebSearchRequest(BaseModel):
    """Modelo para busca na web"""
    query: str = Field(..., min_length=1, max_length=500)
    max_results: int = Field(5, ge=1, le=20)

class WebSearchResponse(BaseModel):
    """Modelo para resposta de busca na web"""
    results: List[Dict[str, Any]]
    query: str
    count: int

class ConversationHistoryResponse(BaseModel):
    """Modelo para histórico de conversas"""
    conversations: List[Dict[str, Any]]
    total_count: int
    timestamp: datetime

class HealthCheckResponse(BaseModel):
    """Modelo para verificação de saúde da aplicação"""
    status: str
    timestamp: datetime
    memory_stats: Optional[Dict[str, Any]] = None
    browser_status: Optional[str] = None
