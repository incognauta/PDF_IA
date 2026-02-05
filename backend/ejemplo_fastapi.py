"""
Ejemplo básico de FastAPI para entender cómo funciona
Este archivo es solo para aprender - no es parte del proyecto final
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

# Crear la aplicación FastAPI
app = FastAPI(
    title="PDF_IA - Ejemplo de Aprendizaje",
    description="API básica para entender FastAPI",
    version="1.0.0"
)

# Modelo Pydantic para validar datos
class DocumentInfo(BaseModel):
    filename: str
    size: int
    type: str

class SummaryResponse(BaseModel):
    success: bool
    message: str
    document_info: Optional[DocumentInfo] = None

# Ruta básica - GET
@app.get("/")
async def root():
    """Ruta raíz - equivale a la página principal"""
    return {"message": "¡Hola! Esta es la API de PDF_IA"}

# Ruta con parámetro - GET
@app.get("/health")
async def health_check():
    """Verificar que la API esté funcionando"""
    return {"status": "healthy", "framework": "FastAPI"}

# Ruta con path parameter - GET
@app.get("/documents/{document_id}")
async def get_document(document_id: int):
    """Obtener información de un documento por ID"""
    return {
        "document_id": document_id,
        "title": f"Documento {document_id}",
        "status": "processed"
    }

# Ruta con query parameters - GET
@app.get("/search")
async def search_documents(
    query: str,
    topic: Optional[str] = None,
    limit: int = 10
):
    """Buscar documentos con parámetros opcionales"""
    return {
        "query": query,
        "topic": topic,
        "limit": limit,
        "results": f"Buscando '{query}' en tema '{topic}' (máximo {limit} resultados)"
    }

# Ruta POST con request body
@app.post("/analyze-text", response_model=SummaryResponse)
async def analyze_text(text: str):
    """Simular análisis de texto"""
    if len(text) < 10:
        raise HTTPException(status_code=400, detail="El texto es muy corto")
    
    return SummaryResponse(
        success=True,
        message=f"Texto analizado: {len(text)} caracteres",
        document_info=DocumentInfo(
            filename="texto_directo",
            size=len(text),
            type="text/plain"
        )
    )

# Ruta para subir archivos - POST
@app.post("/upload", response_model=SummaryResponse)
async def upload_file(file: UploadFile = File(...)):
    """Simular subida de archivo (como subiremos PDFs)"""
    
    # Validar que sea un archivo
    if not file.filename:
        raise HTTPException(status_code=400, detail="No se subió ningún archivo")
    
    # Leer contenido del archivo
    content = await file.read()
    
    # Crear respuesta con información del archivo
    return SummaryResponse(
        success=True,
        message=f"Archivo '{file.filename}' subido correctamente",
        document_info=DocumentInfo(
            filename=file.filename,
            size=len(content),
            type=file.content_type or "unknown"
        )
    )

# Ruta con múltiples métodos HTTP
@app.api_route("/documents", methods=["GET", "POST"])
async def handle_documents(request_method: str = None):
    """Una ruta que maneja múltiples métodos HTTP"""
    return {"method": "GET o POST", "action": "manejar documentos"}

if __name__ == "__main__":
    # Solo para ejecutar directamente con python
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)