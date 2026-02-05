"""
Servicio de IA para procesamiento de texto usando Groq
"""
import os
from groq import Groq
from app.core.config import Settings

settings = Settings()

# Inicializar cliente de Groq
groq_client = None
if settings.GROQ_API_KEY:
    groq_client = Groq(api_key=settings.GROQ_API_KEY)
else:
    print("⚠️  GROQ_API_KEY no configurada. El servicio de IA no estará disponible.")


async def generate_summary(text: str, max_length: int = 500) -> str:
    """
    Genera un resumen del texto usando Groq
    
    Args:
        text: Texto a resumir
        max_length: Longitud máxima del resumen en palabras
        
    Returns:
        Resumen generado
    """
    if not groq_client:
        return "❌ Error: API key de Groq no configurada. Por favor configura GROQ_API_KEY en las variables de entorno."
    
    try:
        # Limitar el texto si es muy largo (Groq tiene límite de tokens)
        max_chars = 15000  # ~3750 palabras aproximadamente
        if len(text) > max_chars:
            text = text[:max_chars] + "..."
        
        prompt = f"""Resume el siguiente texto de manera clara y concisa. 
El resumen debe tener máximo {max_length} palabras y capturar los puntos principales.

Texto:
{text}

Resumen:"""

        response = groq_client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Eres un asistente experto en resumir textos académicos y técnicos. Tus resúmenes son claros, concisos y capturan los puntos principales."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=1000,
        )
        
        summary = response.choices[0].message.content.strip()
        print(f"✅ Resumen generado ({len(summary)} caracteres)")
        return summary
        
    except Exception as e:
        error_msg = f"❌ Error al generar resumen: {str(e)}"
        print(error_msg)
        return error_msg


async def answer_question(text: str, question: str) -> str:
    """
    Responde una pregunta basándose en el texto proporcionado
    
    Args:
        text: Texto de referencia (del PDF)
        question: Pregunta del usuario
        
    Returns:
        Respuesta generada
    """
    if not groq_client:
        return "❌ Error: API key de Groq no configurada."
    
    try:
        # Limitar el texto si es muy largo
        max_chars = 15000
        if len(text) > max_chars:
            text = text[:max_chars] + "..."
        
        prompt = f"""Basándote ÚNICAMENTE en el siguiente texto, responde la pregunta del usuario.
Si la respuesta no se encuentra en el texto, indica que no hay información suficiente.

Texto de referencia:
{text}

Pregunta: {question}

Respuesta:"""

        response = groq_client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Eres un asistente que responde preguntas basándote únicamente en el contexto proporcionado. Eres preciso y admites cuando no tienes información suficiente."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=500,
        )
        
        answer = response.choices[0].message.content.strip()
        print(f"✅ Pregunta respondida")
        return answer
        
    except Exception as e:
        error_msg = f"❌ Error al responder pregunta: {str(e)}"
        print(error_msg)
        return error_msg


async def generate_study_questions(text: str, num_questions: int = 5) -> list[str]:
    """
    Genera preguntas de estudio basadas en el texto
    
    Args:
        text: Texto del documento
        num_questions: Número de preguntas a generar
        
    Returns:
        Lista de preguntas generadas
    """
    if not groq_client:
        return ["❌ Error: API key de Groq no configurada."]
    
    try:
        # Limitar el texto si es muy largo
        max_chars = 15000
        if len(text) > max_chars:
            text = text[:max_chars] + "..."
        
        prompt = f"""Genera {num_questions} preguntas de estudio basadas en el siguiente texto.
Las preguntas deben:
- Ser claras y específicas
- Cubrir los conceptos principales
- Ayudar a verificar la comprensión del tema

Texto:
{text}

Genera las preguntas en formato de lista numerada:"""

        response = groq_client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Eres un profesor experto en crear preguntas de estudio efectivas que ayuden a los estudiantes a comprender y retener el material."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            max_tokens=800,
        )
        
        questions_text = response.choices[0].message.content.strip()
        
        # Parsear las preguntas (asumiendo formato numerado)
        questions = []
        for line in questions_text.split('\n'):
            line = line.strip()
            if line and (line[0].isdigit() or line.startswith('-') or line.startswith('•')):
                # Remover numeración y bullets
                question = line.lstrip('0123456789.-•) ').strip()
                if question:
                    questions.append(question)
        
        print(f"✅ {len(questions)} preguntas generadas")
        return questions[:num_questions]  # Asegurar que no devolvemos más de lo pedido
        
    except Exception as e:
        error_msg = f"❌ Error al generar preguntas: {str(e)}"
        print(error_msg)
        return [error_msg]
