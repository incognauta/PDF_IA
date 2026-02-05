from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from typing import Optional, List
from sqlalchemy.orm import Session
import PyPDF2
import io
import uuid
from datetime import datetime

from app.core.database import get_db
from app.models.document import Document, NotebookType

router = APIRouter()

@router.get("/")
async def list_documents(
    notebook: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Listar todos los documentos procesados
    
    Args:
        notebook: Filtrar por notebook (opcional)
        db: Sesión de base de datos
    """
    query = db.query(Document)
    
    # Filtrar por notebook si se especifica
    if notebook:
        try:
            notebook_type = NotebookType(notebook)
            query = query.filter(Document.notebook == notebook_type)
        except ValueError:
            raise HTTPException(
                status_code=400, 
                detail=f"Notebook inválido. Opciones: {[e.value for e in NotebookType]}"
            )
    
    documents = query.order_by(Document.created_at.desc()).all()
    
    return {
        "total": len(documents),
        "documents": [doc.to_dict_summary() for doc in documents]
    }

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    notebook: str = Form(default="general"),
    db: Session = Depends(get_db)
):
    """
    Subir un nuevo documento PDF y extraer su texto
    
    Args:
        file: Archivo PDF a procesar
        notebook: Notebook temático donde guardar (matematicas, leyes, ciencias, general)
        db: Sesión de base de datos
    
    Returns:
        Información del documento procesado incluyendo ID, texto extraído y metadatos
    """
    # Validar que sea un PDF
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Solo se aceptan archivos PDF")
    
    # Validar notebook
    try:
        notebook_type = NotebookType(notebook)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail=f"Notebook inválido. Opciones: {[e.value for e in NotebookType]}"
        )
    
    try:
        # Leer el contenido del archivo
        contents = await file.read()
        
        # Crear un objeto de archivo en memoria para PyPDF2
        pdf_file = io.BytesIO(contents)
        
        # Leer el PDF
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        
        # Extraer texto de todas las páginas
        text_content = ""
        for page_num, page in enumerate(pdf_reader.pages):
            text_content += page.extract_text() + "\n"
        
        # Limpiar el texto: remover caracteres nulos y otros caracteres problemáticos
        # que PostgreSQL no acepta
        text_content = text_content.replace('\x00', '')  # Remover NUL characters
        text_content = ''.join(char for char in text_content if char.isprintable() or char in '\n\t\r')
        
        # Crear documento en la base de datos
        document = Document(
            filename=file.filename,
            notebook=notebook_type,
            num_pages=len(pdf_reader.pages),
            text_content=text_content,
            size_bytes=len(contents)
        )
        
        db.add(document)
        db.commit()
        db.refresh(document)
        
        print(f"✅ Documento guardado en BD: {file.filename} (ID: {document.id})")
        
        # Retornar información resumida
        return {
            "id": str(document.id),
            "filename": document.filename,
            "notebook": document.notebook.value,
            "num_pages": document.num_pages,
            "text_preview": text_content[:500] + "..." if len(text_content) > 500 else text_content,
            "upload_date": document.created_at.isoformat(),
            "size_bytes": document.size_bytes
        }
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error al procesar PDF: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error al procesar el PDF: {str(e)}")

@router.get("/{document_id}")
async def get_document(document_id: str, db: Session = Depends(get_db)):
    """Obtener información de un documento específico"""
    try:
        doc_uuid = uuid.UUID(document_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="ID de documento inválido")
    
    document = db.query(Document).filter(Document.id == doc_uuid).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    
    return document.to_dict()
