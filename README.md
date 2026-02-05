# 📚 PDF IA - Sistema Inteligente de Análisis de Documentos

Sistema de IA para procesar documentos PDF, generar resúmenes automáticos, responder preguntas y crear material de estudio usando Groq AI.

## 🚀 Características

- 📄 **Procesamiento de PDFs**: Extrae y analiza texto de documentos PDF
- 🤖 **Resúmenes con IA**: Genera resúmenes automáticos usando Groq (llama-3.1-8b-instant)
- 💬 **Chat Inteligente**: Haz preguntas sobre el contenido del documento
- 📝 **Preguntas de Estudio**: Genera automáticamente preguntas para estudiar
- 📚 **Organización por Notebooks**: Categoriza tus documentos (Matemáticas, Leyes, Ciencias, General)
- 🎨 **Interfaz Moderna**: UI con React + Material-UI y drag-and-drop

## 🛠️ Stack Tecnológico

### Backend
- **FastAPI** - Framework web moderno y rápido
- **Python 3.12+** - Lenguaje de programación
- **Groq AI** - LLM ultra-rápido para procesamiento de lenguaje natural
- **PyPDF2** - Extracción de texto de PDFs
- **Uvicorn** - Servidor ASGI

### Frontend
- **React 18** - Librería de UI
- **Vite** - Build tool rápido
- **Material-UI** - Componentes de diseño
- **Axios** - Cliente HTTP
- **react-dropzone** - Upload de archivos con drag-and-drop

## 📋 Requisitos Previos

- Python 3.12 o superior
- Node.js 18 o superior
- npm o yarn
- Cuenta en [Groq](https://console.groq.com) (gratis)

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone <tu-repo-url>
cd PDF_IA
```

### 2. Configurar Backend

```bash
# Entrar a la carpeta backend
cd backend

# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate     # En Windows

# Instalar dependencias
pip install -r requirements.txt
```

### 3. Configurar Variables de Entorno

Crea un archivo `.env` en la carpeta `backend/`:

```env
# API Key de Groq (obtener en https://console.groq.com)
GROQ_API_KEY=tu-api-key-aqui

# Configuración del servidor
BACKEND_CORS_ORIGINS=["http://localhost:5173","http://127.0.0.1:5173"]

# Opcional: OpenAI como fallback
# OPENAI_API_KEY=tu-openai-key-aqui
```

### 4. Configurar Frontend

```bash
# Desde la raíz del proyecto
cd frontend

# Instalar dependencias
npm install
```

## 🚀 Ejecutar el Proyecto

### Iniciar Backend

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

El backend estará disponible en:
- API: http://127.0.0.1:8001
- Documentación: http://127.0.0.1:8001/docs

### Iniciar Frontend

En otra terminal:

```bash
cd frontend
npm run dev
```

El frontend estará disponible en: http://localhost:5173

## 📖 Uso

1. **Abre la aplicación** en http://localhost:5173
2. **Selecciona un notebook** (Matemáticas, Leyes, Ciencias o General)
3. **Sube un PDF** arrastrándolo o haciendo clic en el área de carga
4. **Espera el procesamiento** - La IA generará automáticamente un resumen
5. **Interactúa**:
   - Tab **Resumen**: Lee el resumen generado automáticamente
   - Tab **Chat**: Haz preguntas sobre el documento
   - Tab **Preguntas**: Genera preguntas de estudio automáticas

## 🔑 Obtener API Key de Groq

1. Visita https://console.groq.com
2. Crea una cuenta gratuita
3. Ve a "API Keys" en el dashboard
4. Crea una nueva API key
5. Cópiala y pégala en el archivo `.env`

**Plan gratuito de Groq:**
- 30,000 tokens/minuto
- 14,400 requests/día
- Respuestas ultra-rápidas (~0.3-1 segundo)

## 📁 Estructura del Proyecto

```
PDF_IA/
├── backend/
│   ├── app/
│   │   ├── api/v1/endpoints/    # Endpoints REST
│   │   ├── core/                # Configuración
│   │   ├── models/              # Modelos de datos
│   │   ├── services/            # Lógica de negocio
│   │   │   └── llm_service.py   # Integración con Groq
│   │   └── main.py              # App principal
│   ├── requirements.txt
│   └── .env                     # Variables de entorno (crear)
│
├── frontend/
│   ├── src/
│   │   ├── components/          # Componentes React
│   │   ├── services/            # Servicios API
│   │   └── main.jsx             # Punto de entrada
│   └── package.json
│
├── .gitignore
└── README.md
```

## 🔧 Endpoints de la API

### Documentos
- `POST /api/v1/documents/upload` - Subir PDF
- `GET /api/v1/documents/` - Listar documentos
- `GET /api/v1/documents/{id}` - Obtener documento

### Resúmenes
- `POST /api/v1/summaries/generate` - Generar resumen
- `GET /api/v1/summaries/{document_id}` - Obtener resumen

### Chat
- `POST /api/v1/chat/` - Hacer pregunta sobre documento
- `POST /api/v1/chat/study-questions` - Generar preguntas de estudio

## 🐛 Solución de Problemas

### Backend no inicia
```bash
# Verificar que el puerto 8001 no esté en uso
lsof -i :8001

# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### Frontend no conecta con backend
- Verifica que el backend esté corriendo en http://127.0.0.1:8001
- Revisa la consola del navegador (F12) para errores CORS
- Asegúrate de que BACKEND_CORS_ORIGINS incluye localhost:5173

### Error "API Key inválida"
- Verifica que GROQ_API_KEY esté correctamente configurada en `.env`
- Reinicia el servidor backend después de editar `.env`
- Verifica tu API key en https://console.groq.com

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📝 Próximas Funcionalidades

- [ ] Persistencia en base de datos (PostgreSQL)
- [ ] Búsqueda semántica con embeddings
- [ ] Autenticación de usuarios
- [ ] Exportar resúmenes y preguntas
- [ ] Soporte para más formatos (DOCX, TXT)
- [ ] Comparación entre documentos
- [ ] Historial de conversaciones

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👨‍💻 Autor

Desarrollado con ❤️ usando FastAPI, React y Groq AI

---

**¿Necesitas ayuda?** Abre un issue en GitHub o revisa la documentación en `/docs`
