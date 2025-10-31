import os
from pydantic import BaseSettings
from dotenv import load_dotenv

# Cargar variables de entorno desde un archivo .env si existe
load_dotenv()

class Settings(BaseSettings):
    # Configuración de la aplicación
    APP_NAME: str = "API Consumer"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Configuración de APIs externas
    EXTERNAL_API_URL: str = os.getenv("EXTERNAL_API_URL", "https://jsonplaceholder.typicode.com")
    API_KEY: str = os.getenv("API_KEY", "")
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Crear una instancia de configuración
settings = Settings()