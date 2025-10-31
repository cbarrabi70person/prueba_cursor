from fastapi import FastAPI, HTTPException
import requests
import os
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

# Inicializar la aplicación FastAPI
app = FastAPI(
    title="API Consumer",
    description="Servicio para consumir APIs externas",
    version="1.0.0"
)

# Modelo para la respuesta genérica
class ApiResponse(BaseModel):
    success: bool
    data: Optional[Dict[str, Any]] = None
    message: Optional[str] = None

# Ruta de bienvenida
@app.get("/", tags=["Home"])
def read_root():
    return {"message": "Bienvenido a la API Consumer", "status": "online"}

# Ejemplo de consumo de una API pública (JSONPlaceholder)
@app.get("/posts", response_model=List[Dict[str, Any]], tags=["External API"])
async def get_posts():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts")
        response.raise_for_status()  # Lanza una excepción si el status code es 4XX/5XX
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error al consumir la API externa: {str(e)}")

# Obtener un post específico por ID
@app.get("/posts/{post_id}", response_model=Dict[str, Any], tags=["External API"])
async def get_post(post_id: int):
    try:
        response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error al consumir la API externa: {str(e)}")

# Modelo para crear un nuevo post
class PostCreate(BaseModel):
    title: str
    body: str
    userId: int

# Crear un nuevo post
@app.post("/posts", response_model=Dict[str, Any], tags=["External API"])
async def create_post(post: PostCreate):
    try:
        response = requests.post(
            "https://jsonplaceholder.typicode.com/posts",
            json=post.dict()
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error al crear el post: {str(e)}")

# Ruta para consumir una API con autenticación (ejemplo)
@app.get("/secured-api", response_model=ApiResponse, tags=["Secured API"])
async def get_secured_data(api_key: str):
    if not api_key:
        raise HTTPException(status_code=401, detail="API key es requerida")
    
    try:
        # Ejemplo de consumo de API con autenticación
        # En un caso real, podrías usar variables de entorno para las claves API
        headers = {"Authorization": f"Bearer {api_key}"}
        # Esta URL es solo un ejemplo, deberías reemplazarla con una API real
        response = requests.get("https://api.ejemplo.com/data", headers=headers)
        
        if response.status_code == 200:
            return ApiResponse(success=True, data=response.json())
        else:
            return ApiResponse(success=False, message=f"Error: {response.status_code}")
    except Exception as e:
        return ApiResponse(success=False, message=f"Error: {str(e)}")