"""
Modelo de datos para documentos PDF
"""
from sqlalchemy import Column, String, Integer, Text, DateTime, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
import enum

from app.core.database import Base


class NotebookType(str, enum.Enum):
    """Tipos de notebooks temáticos"""
    MATEMATICAS = "matematicas"
    LEYES = "leyes"
    CIENCIAS = "ciencias"
    GENERAL = "general"


class Document(Base):
    """
    Modelo de documento PDF procesado
    """
    __tablename__ = "documents"
    
    # Identificador único
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    
    # Información del archivo
    filename = Column(String(255), nullable=False, index=True)
    file_path = Column(String(500), nullable=True)  # Ruta donde se guardó el PDF
    size_bytes = Column(Integer, nullable=False, default=0)
    num_pages = Column(Integer, nullable=False, default=0)
    
    # Categorización
    notebook = Column(
        SQLEnum(NotebookType, name="notebook_type", create_type=True),
        nullable=False,
        default=NotebookType.GENERAL,
        index=True
    )
    
    # Contenido
    text_content = Column(Text, nullable=False)  # Texto extraído del PDF
    summary = Column(Text, nullable=True)  # Resumen generado por IA
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<Document(id={self.id}, filename={self.filename}, notebook={self.notebook})>"
    
    def to_dict(self):
        """Convierte el documento a diccionario para serialización JSON"""
        return {
            "id": str(self.id),
            "filename": self.filename,
            "file_path": self.file_path,
            "size_bytes": self.size_bytes,
            "num_pages": self.num_pages,
            "notebook": self.notebook.value if isinstance(self.notebook, NotebookType) else self.notebook,
            "text_content": self.text_content,
            "summary": self.summary,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
    
    def to_dict_summary(self):
        """Versión resumida sin el texto completo (para listados)"""
        return {
            "id": str(self.id),
            "filename": self.filename,
            "size_bytes": self.size_bytes,
            "num_pages": self.num_pages,
            "notebook": self.notebook.value if isinstance(self.notebook, NotebookType) else self.notebook,
            "has_summary": self.summary is not None,
            "text_preview": self.text_content[:500] + "..." if self.text_content and len(self.text_content) > 500 else self.text_content,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
