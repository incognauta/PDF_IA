from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import uuid

from app.services.llm_service import answer_question, generate_study_questions
from app.core.database import get_db
from app.models.document import Document

router = APIRouter()

class ChatRequest(BaseModel):
    document_id: str
    question: str

@router.post("/")
async def chat_with_document(request: ChatRequest, db: Session = Depends(get_db)):
    """
    Realiza una pregunta sobre un documento
    
    Args:
        request: Solicitud con document_id y question
        db: Sesión de base de datos
        
    Returns:
        Respuesta generada por la IA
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
    
    # Responder la pregunta usando Groq
    answer = await answer_question(document.text_content, request.question)
    
    return {
        "document_id": str(document.id),
        "question": request.question,
        "answer": answer
    }

@router.post("/study-questions")
async def generate_questions(
    document_id: str, 
    num_questions: int = 5,
    db: Session = Depends(get_db)
):
    """
    Genera preguntas de estudio para un documento
    
    Args:
        document_id: ID del documento
        num_questions: Número de preguntas a generar
        db: Sesión de base de datos
        
    Returns:
        Lista de preguntas generadas
    """
    # Validar UUID
    try:
        doc_uuid = uuid.UUID(document_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="ID de documento inválido")
    
    # Verificar que el documento existe
    document = db.query(Document).filter(Document.id == doc_uuid).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    
    if not document.text_content:
        raise HTTPException(status_code=400, detail="El documento no tiene contenido de texto")
    
    # Generar preguntas usando Groq
    questions = await generate_study_questions(document.text_content, num_questions)
    
    return {
        "document_id": str(document.id),
        "questions": questions,
        "count": len(questions)
    }
