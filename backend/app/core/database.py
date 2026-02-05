"""
Configuración de base de datos con SQLAlchemy
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Crear engine de SQLAlchemy
# Para PostgreSQL con Docker: postgresql://pdf_ia_user:pdf_ia_password@localhost:5432/pdf_ia_db
# Para desarrollo sin Docker (SQLite): sqlite:///./pdf_ia.db
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,  # Verifica conexiones antes de usarlas
    echo=settings.DEBUG,  # Log de queries SQL en modo debug
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos
Base = declarative_base()


def get_db():
    """
    Dependency para obtener sesión de base de datos
    Se usa en endpoints de FastAPI con Depends()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Inicializa la base de datos creando todas las tablas
    Debe llamarse al inicio de la aplicación
    """
    # Importar todos los modelos aquí para que SQLAlchemy los registre
    from app.models.document import Document  # noqa: F401
    
    # Crear todas las tablas
    Base.metadata.create_all(bind=engine)
    print("✅ Base de datos inicializada correctamente")


def drop_db():
    """
    CUIDADO: Elimina todas las tablas de la base de datos
    Solo usar en desarrollo
    """
    Base.metadata.drop_all(bind=engine)
    print("⚠️  Todas las tablas han sido eliminadas")
