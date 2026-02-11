import os
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # Aplicação
    APP_NAME: str = "IA Assistente Pessoal"
    APP_DEBUG: bool = True
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    
    # API Keys
    GEMINI_API_KEY: str = ""
    SECRET_KEY: str = ""
    
    # Caminhos
    BASE_DIR: Path = Path(__file__).parent.parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    CHROMA_DB_PATH: Path = DATA_DIR / "chroma_db"
    HISTORY_DB_PATH: Path = DATA_DIR / "history.db"
    BROWSER_PROFILE_PATH: Path = DATA_DIR / "browser_profile"
    
    # Credenciais Google
    GOOGLE_EMAIL: str = ""
    GOOGLE_PASSWORD: str = ""
    
    # Configurações de memória
    MAX_MEMORY_ITEMS: int = 10000
    EMBEDDING_MODEL: str = "models/embedding-001"
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    # CORS
    CORS_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True
    
    def __init__(self, **data):
        super().__init__(**data)
        # Criar diretórios necessários
        self.DATA_DIR.mkdir(exist_ok=True)
        self.CHROMA_DB_PATH.mkdir(exist_ok=True)
        self.BROWSER_PROFILE_PATH.mkdir(exist_ok=True)

# Instância global de configurações
settings = Settings()
