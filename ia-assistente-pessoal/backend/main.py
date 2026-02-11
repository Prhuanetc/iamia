import asyncio
from fastapi import FastAPI, HTTPException, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime
from typing import Optional
import json

from backend.core.config import settings
from backend.models.schemas import (
    MessageRequest, MessageResponse, PersistentCommandRequest, PersistentCommandResponse,
    MemorySearchRequest, MemorySearchResponse, MemoryStatsResponse,
    BrowserAutomationRequest, BrowserAutomationResponse, ImageAnalysisRequest,
    ImageAnalysisResponse, WebSearchRequest, WebSearchResponse,
    ConversationHistoryResponse, HealthCheckResponse
)
from backend.services.memory_service import memory_service
from backend.services.ai_service import ai_service
from backend.services.browser_automation import browser_automation, run_automation_task

# Criar aplicação FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    description="API para Assistente de IA com Memória Persistente",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# WebSocket manager para chat em tempo real
class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                print(f"Erro ao enviar mensagem: {e}")

manager = ConnectionManager()

# ==================== ENDPOINTS DE SAÚDE ====================

@app.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """Verificar saúde da aplicação"""
    return HealthCheckResponse(
        status="ok",
        timestamp=datetime.now(),
        memory_stats=memory_service.get_memory_stats(),
        browser_status="initialized" if browser_automation.browser else "not_initialized"
    )

# ==================== ENDPOINTS DE CHAT ====================

@app.post("/api/message", response_model=MessageResponse)
async def send_message(request: MessageRequest):
    """Enviar mensagem para o assistente de IA"""
    try:
        # Processar mensagem
        response = ai_service.chat_simple(request.message)
        
        return MessageResponse(
            response=response,
            timestamp=datetime.now(),
            memory_used=request.include_memory_context,
            conversation_id=None
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket para chat em tempo real"""
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            # Processar mensagem
            user_message = message_data.get("message", "")
            response = ai_service.chat_simple(user_message)
            
            # Enviar resposta
            await websocket.send_json({
                "type": "response",
                "message": response,
                "timestamp": datetime.now().isoformat()
            })
    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        print(f"Erro no WebSocket: {e}")
        manager.disconnect(websocket)

# ==================== ENDPOINTS DE MEMÓRIA ====================

@app.get("/api/memory/stats", response_model=MemoryStatsResponse)
async def get_memory_stats():
    """Obter estatísticas de memória"""
    stats = memory_service.get_memory_stats()
    return MemoryStatsResponse(**stats)

@app.post("/api/memory/search", response_model=MemorySearchResponse)
async def search_memory(request: MemorySearchRequest):
    """Buscar na memória"""
    try:
        if request.collection == "conversations":
            results = memory_service.search_conversations(request.query, request.n_results)
        elif request.collection == "commands":
            results = memory_service.search_commands(request.query, request.n_results)
        elif request.collection == "context":
            results = memory_service.search_context(request.query, request.n_results)
        else:
            raise ValueError("Coleção inválida")
        
        return MemorySearchResponse(
            results=results,
            query=request.query,
            collection=request.collection,
            count=len(results)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/memory/{item_id}")
async def delete_memory_item(item_id: str, collection: str = "conversations"):
    """Deletar item da memória"""
    try:
        success = memory_service.delete_item(item_id, collection)
        return {"success": success, "item_id": item_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/memory/clear")
async def clear_memory(collection: str = "conversations"):
    """Limpar coleção de memória"""
    try:
        success = memory_service.clear_collection(collection)
        return {"success": success, "collection": collection}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== ENDPOINTS DE COMANDOS PERSISTENTES ====================

@app.post("/api/commands", response_model=PersistentCommandResponse)
async def create_command(request: PersistentCommandRequest):
    """Criar novo comando persistente"""
    try:
        command_id = memory_service.store_persistent_command(
            request.command,
            request.description,
            request.metadata
        )
        
        return PersistentCommandResponse(
            id=command_id,
            command=request.command,
            description=request.description,
            active=request.active,
            timestamp=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/commands")
async def get_active_commands():
    """Obter todos os comandos persistentes ativos"""
    try:
        commands = memory_service.get_all_active_commands()
        return {"commands": commands, "count": len(commands)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/api/commands/{command_id}")
async def update_command_status(command_id: str, active: bool):
    """Ativar ou desativar um comando"""
    try:
        success = memory_service.update_command_status(command_id, active)
        return {"success": success, "command_id": command_id, "active": active}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== ENDPOINTS DE ANÁLISE DE IMAGEM ====================

@app.post("/api/analyze-image", response_model=ImageAnalysisResponse)
async def analyze_image(request: ImageAnalysisRequest):
    """Analisar imagem com Gemini Vision"""
    try:
        analysis = ai_service._analyze_image(request.image_path)
        
        return ImageAnalysisResponse(
            analysis=analysis,
            image_path=request.image_path,
            timestamp=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/upload-image")
async def upload_image(file: UploadFile = File(...)):
    """Upload de imagem para análise"""
    try:
        # Salvar arquivo
        filepath = settings.DATA_DIR / file.filename
        with open(filepath, "wb") as f:
            f.write(await file.read())
        
        return {"success": True, "filepath": str(filepath), "filename": file.filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== ENDPOINTS DE AUTOMAÇÃO DE NAVEGADOR ====================

@app.post("/api/browser/initialize")
async def initialize_browser():
    """Inicializar navegador"""
    try:
        success = await browser_automation.initialize()
        return {"success": success, "message": "Navegador inicializado" if success else "Erro ao inicializar"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/browser/login-google")
async def login_google():
    """Fazer login automático no Google"""
    try:
        success = await browser_automation.login_google(
            settings.GOOGLE_EMAIL,
            settings.GOOGLE_PASSWORD
        )
        return {"success": success, "message": "Login realizado" if success else "Erro ao fazer login"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/browser/automate", response_model=BrowserAutomationResponse)
async def automate_browser(request: BrowserAutomationRequest):
    """Executar ação de automação no navegador"""
    try:
        result = None
        success = False
        error = None
        
        if request.action == "navigate":
            success = await browser_automation.navigate_to(request.url)
        
        elif request.action == "fill_form":
            success = await browser_automation.fill_form(request.form_data or {})
        
        elif request.action == "click":
            success = await browser_automation.click_element(request.selector)
        
        elif request.action == "extract_text":
            result = await browser_automation.extract_text(request.selector)
            success = result is not None
        
        elif request.action == "extract_all":
            result = await browser_automation.extract_all_text(request.selector)
            success = True
        
        elif request.action == "screenshot":
            result = await browser_automation.take_screenshot()
            success = result is not None
        
        elif request.action == "wait":
            success = await browser_automation.wait_for_element(request.selector)
        
        elif request.action == "execute_js":
            result = await browser_automation.execute_javascript(request.script)
            success = result is not None
        
        else:
            error = "Ação não reconhecida"
        
        return BrowserAutomationResponse(
            success=success,
            action=request.action,
            result=result,
            error=error,
            timestamp=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/browser/history")
async def get_browser_history():
    """Obter histórico de automações"""
    try:
        history = browser_automation.get_automation_history()
        return {"history": history, "count": len(history)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/browser/close")
async def close_browser():
    """Fechar navegador"""
    try:
        await browser_automation.close()
        return {"success": True, "message": "Navegador fechado"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== ENDPOINTS DE CONTEXTO ====================

@app.get("/api/context")
async def get_memory_context():
    """Obter contexto completo de memória"""
    try:
        context = ai_service.get_memory_context()
        return {"context": context}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==================== INICIALIZAÇÃO ====================

@app.on_event("startup")
async def startup_event():
    """Eventos de inicialização"""
    print(f"✓ Iniciando {settings.APP_NAME}")
    print(f"✓ Memória: {memory_service.get_memory_stats()}")
    
    # Inicializar navegador
    try:
        await browser_automation.initialize()
        print("✓ Navegador inicializado")
    except Exception as e:
        print(f"✗ Erro ao inicializar navegador: {e}")

@app.on_event("shutdown")
async def shutdown_event():
    """Eventos de encerramento"""
    print(f"✓ Encerrando {settings.APP_NAME}")
    try:
        await browser_automation.close()
    except Exception as e:
        print(f"✗ Erro ao fechar navegador: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.APP_HOST,
        port=settings.APP_PORT,
        reload=settings.APP_DEBUG
    )
