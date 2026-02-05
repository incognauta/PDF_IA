"""
Sistema de base de datos SQLite para persistencia
"""
import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any
import hashlib

# Ruta de la base de datos
DB_PATH = Path(__file__).parent.parent / "data" / "pdf_ia.db"
DB_PATH.parent.mkdir(exist_ok=True)


def get_connection():
    """Obtener conexión a la base de datos"""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row  # Para acceder por nombre de columna
    return conn


def init_database():
    """Inicializar tablas de la base de datos"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Tabla de documentos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id TEXT PRIMARY KEY,
            filename TEXT NOT NULL,
            file_hash TEXT UNIQUE NOT NULL,
            notebook TEXT NOT NULL,
            num_pages INTEGER,
            text_content TEXT,
            upload_date TEXT NOT NULL,
            size_bytes INTEGER,
            file_path TEXT
        )
    """)
    
    # Tabla de resúmenes (1 resumen por documento)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS summaries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id TEXT NOT NULL,
            summary TEXT NOT NULL,
            generated_date TEXT NOT NULL,
            length INTEGER,
            FOREIGN KEY (document_id) REFERENCES documents(id),
            UNIQUE(document_id)
        )
    """)
    
    # Tabla de historial de chat
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id TEXT NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id)
        )
    """)
    
    # Tabla de preguntas de estudio
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id TEXT NOT NULL,
            questions TEXT NOT NULL,
            generated_date TEXT NOT NULL,
            num_questions INTEGER,
            FOREIGN KEY (document_id) REFERENCES documents(id)
        )
    """)
    
    # Índices para búsquedas rápidas
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_filename ON documents(filename)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_file_hash ON documents(file_hash)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_notebook ON documents(notebook)")
    
    conn.commit()
    conn.close()
    print("✅ Base de datos inicializada")


def calculate_file_hash(file_content: bytes) -> str:
    """Calcular hash SHA256 del archivo para detectar duplicados"""
    return hashlib.sha256(file_content).hexdigest()


# ============================================
# OPERACIONES DE DOCUMENTOS
# ============================================

def save_document(doc_data: Dict[str, Any]) -> bool:
    """
    Guardar documento en la base de datos
    
    Args:
        doc_data: Diccionario con datos del documento
        
    Returns:
        True si se guardó correctamente
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO documents 
            (id, filename, file_hash, notebook, num_pages, text_content, 
             upload_date, size_bytes, file_path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            doc_data['id'],
            doc_data['filename'],
            doc_data['file_hash'],
            doc_data['notebook'],
            doc_data.get('num_pages'),
            doc_data.get('text_content'),
            doc_data.get('upload_date', datetime.now().isoformat()),
            doc_data.get('size_bytes'),
            doc_data.get('file_path')
        ))
        conn.commit()
        return True
    except sqlite3.IntegrityError as e:
        print(f"⚠️  Documento duplicado: {e}")
        return False
    finally:
        conn.close()


def find_document_by_hash(file_hash: str) -> Optional[Dict[str, Any]]:
    """
    Buscar documento por hash para detectar duplicados
    
    Args:
        file_hash: Hash SHA256 del archivo
        
    Returns:
        Diccionario con datos del documento o None
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM documents WHERE file_hash = ?", (file_hash,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return dict(row)
    return None


def find_document_by_filename(filename: str, notebook: str = None) -> Optional[Dict[str, Any]]:
    """
    Buscar documento por nombre de archivo
    
    Args:
        filename: Nombre del archivo
        notebook: Notebook (opcional para filtrar)
        
    Returns:
        Diccionario con datos del documento o None
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    if notebook:
        cursor.execute(
            "SELECT * FROM documents WHERE filename = ? AND notebook = ? ORDER BY upload_date DESC LIMIT 1",
            (filename, notebook)
        )
    else:
        cursor.execute(
            "SELECT * FROM documents WHERE filename = ? ORDER BY upload_date DESC LIMIT 1",
            (filename,)
        )
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return dict(row)
    return None


def get_document(document_id: str) -> Optional[Dict[str, Any]]:
    """Obtener documento por ID"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM documents WHERE id = ?", (document_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return dict(row)
    return None


def get_all_documents(notebook: str = None) -> List[Dict[str, Any]]:
    """Obtener todos los documentos, opcionalmente filtrados por notebook"""
    conn = get_connection()
    cursor = conn.cursor()
    
    if notebook:
        cursor.execute(
            "SELECT * FROM documents WHERE notebook = ? ORDER BY upload_date DESC",
            (notebook,)
        )
    else:
        cursor.execute("SELECT * FROM documents ORDER BY upload_date DESC")
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


# ============================================
# OPERACIONES DE RESÚMENES
# ============================================

def save_summary(document_id: str, summary: str) -> bool:
    """Guardar resumen de un documento"""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT OR REPLACE INTO summaries 
            (document_id, summary, generated_date, length)
            VALUES (?, ?, ?, ?)
        """, (
            document_id,
            summary,
            datetime.now().isoformat(),
            len(summary)
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"❌ Error guardando resumen: {e}")
        return False
    finally:
        conn.close()


def get_summary(document_id: str) -> Optional[str]:
    """Obtener resumen de un documento"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT summary FROM summaries WHERE document_id = ?", (document_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return row['summary']
    return None


# ============================================
# OPERACIONES DE CHAT
# ============================================

def save_chat_message(document_id: str, question: str, answer: str) -> bool:
    """Guardar pregunta y respuesta del chat"""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO chat_history 
            (document_id, question, answer, timestamp)
            VALUES (?, ?, ?, ?)
        """, (
            document_id,
            question,
            answer,
            datetime.now().isoformat()
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"❌ Error guardando chat: {e}")
        return False
    finally:
        conn.close()


def find_similar_question(document_id: str, question: str) -> Optional[str]:
    """
    Buscar si ya existe una pregunta similar para reutilizar respuesta
    Comparación simple por ahora (puede mejorarse con embeddings)
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    # Normalizar pregunta
    q_normalized = question.lower().strip()
    
    cursor.execute("""
        SELECT answer FROM chat_history 
        WHERE document_id = ? AND LOWER(question) = ?
        ORDER BY timestamp DESC LIMIT 1
    """, (document_id, q_normalized))
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return row['answer']
    return None


def get_chat_history(document_id: str, limit: int = 50) -> List[Dict[str, Any]]:
    """Obtener historial de chat de un documento"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT question, answer, timestamp 
        FROM chat_history 
        WHERE document_id = ? 
        ORDER BY timestamp DESC 
        LIMIT ?
    """, (document_id, limit))
    
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]


# ============================================
# OPERACIONES DE PREGUNTAS DE ESTUDIO
# ============================================

def save_study_questions(document_id: str, questions: List[str]) -> bool:
    """Guardar preguntas de estudio de un documento"""
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Guardar como JSON
        questions_json = json.dumps(questions, ensure_ascii=False)
        
        cursor.execute("""
            INSERT OR REPLACE INTO study_questions 
            (document_id, questions, generated_date, num_questions)
            VALUES (?, ?, ?, ?)
        """, (
            document_id,
            questions_json,
            datetime.now().isoformat(),
            len(questions)
        ))
        conn.commit()
        return True
    except Exception as e:
        print(f"❌ Error guardando preguntas: {e}")
        return False
    finally:
        conn.close()


def get_study_questions(document_id: str) -> Optional[List[str]]:
    """Obtener preguntas de estudio de un documento"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT questions FROM study_questions 
        WHERE document_id = ? 
        ORDER BY generated_date DESC 
        LIMIT 1
    """, (document_id,))
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return json.loads(row['questions'])
    return None


# Inicializar BD al importar el módulo
init_database()
