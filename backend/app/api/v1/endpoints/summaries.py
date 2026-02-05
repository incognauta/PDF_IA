from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import uuid

from app.services.llm_service import generate_summary
from app.core.database import get_db
from app.models.document import Document

router = APIRouter()

class SummaryRequest(BaseModel):
    document_id: str
    max_length: int = 500

@router.post("/generate")
async def generate_document_summary(
    request: SummaryRequest,
    db: Session = Depends(get_db)
):
    """
    Genera un resumen del documento usando Groq
    
    Args:
        request: Solicitud con document_id y max_length
        db: Sesión de base de datos
        
    Returns:
        Resumen generado por la IA
    """
    # Validar UUID
    try:
        doc_uuid = uuid.UUID(request.document_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="ID de documento inválido")
    
    # Verificar que el documento existe
    document = db.query(Document).filter(Document.id == doc_uuid).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    
    if not document.text_content:
        raise HTTPException(status_code=400, detail="El documento no tiene contenido de texto")
    
    # Generar resumen usando Groq
    summary = await generate_summary(document.text_content, max_length=request.max_length)
    
    # Guardar el resumen en la base de datos
    document.summary = summary
    db.commit()
    
    print(f"✅ Resumen guardado en BD para documento {document.id}")
    
    return {
        "document_id": str(document.id),
        "summary": summary,
        "length": len(summary),
    }

@router.get("/{document_id}")
async def get_document_summary(document_id: str, db: Session = Depends(get_db)):
    """Obtener el resumen de un documento"""
    try:
        doc_uuid = uuid.UUID(document_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="ID de documento inválido")
    
    document = db.query(Document).filter(Document.id == doc_uuid).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    
    if not document.summary:
        raise HTTPException(
            status_code=404, 
            detail="El documento no tiene resumen. Genera uno primero usando POST /summaries/generate"
        )
    
    return {
        "document_id": str(document.id),
        "summary": document.summary,
        "filename": document.filename,
        "notebook": document.notebook.value
    }
