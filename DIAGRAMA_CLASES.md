# 📊 Diagrama de Clases - PDF_IA

Este documento contiene el diagrama de clases completo del sistema PDF_IA.

## 🏗️ Arquitectura General

```mermaid
graph TB
    subgraph Frontend["🎨 FRONTEND (React)"]
        App[App.jsx]
        Header[Header]
        DocumentList[DocumentList]
        MainContent[MainContent]
        FileUpload[FileUpload]
        DocumentViewer[DocumentViewer]
        Sidebar[Sidebar]
        ApiService[API Service]
    end
    
    subgraph Backend["⚙️ BACKEND (FastAPI)"]
        Main[main.py]
        
        subgraph API["📡 API Endpoints"]
            DocEndpoint[documents.py]
            SummaryEndpoint[summaries.py]
            ChatEndpoint[chat.py]
            NotebookEndpoint[notebooks.py]
        end
        
        subgraph Services["🔧 Services"]
            LLMService[llm_service.py]
        end
        
        subgraph Models["📦 Models"]
            Document[Document]
            NotebookType[NotebookType]
        end
        
        subgraph Core["🎯 Core"]
            Config[config.py]
            Database[database.py]
        end
    end
    
    subgraph External["🌐 Servicios Externos"]
        PostgreSQL[(PostgreSQL)]
        Groq[Groq AI API]
    end
    
    App --> Header
    App --> DocumentList
    App --> MainContent
    MainContent --> FileUpload
    MainContent --> DocumentViewer
    App --> Sidebar
    
    DocumentList --> ApiService
    FileUpload --> ApiService
    DocumentViewer --> ApiService
    
    ApiService -->|HTTP| Main
    
    Main --> DocEndpoint
    Main --> SummaryEndpoint
    Main --> ChatEndpoint
    Main --> NotebookEndpoint
    
    DocEndpoint --> Document
    SummaryEndpoint --> Document
    ChatEndpoint --> Document
    
    DocEndpoint --> Database
    SummaryEndpoint --> LLMService
    ChatEndpoint --> LLMService
    
    LLMService --> Groq
    Database --> PostgreSQL
    
    Config --> Database
    Config --> LLMService
```

## 📦 Diagrama de Clases Detallado

```mermaid
classDiagram
    %% ========== BACKEND MODELS ==========
    class Document {
        +UUID id
        +String filename
        +String file_path
        +Integer size_bytes
        +Integer num_pages
        +NotebookType notebook
        +Text text_content
        +Text summary
        +DateTime created_at
        +DateTime updated_at
        +to_dict() dict
        +to_dict_summary() dict
    }
    
    class NotebookType {
        <<enumeration>>
        MATEMATICAS
        LEYES
        CIENCIAS
        GENERAL
    }
    
    %% ========== BACKEND SERVICES ==========
    class LLMService {
        -Groq groq_client
        +generate_summary(text, max_length) String
        +answer_question(text, question) String
        +generate_study_questions(text, num) List~String~
    }
    
    class DatabaseService {
        -Engine engine
        -SessionLocal sessionmaker
        +get_db() Session
        +init_db() void
        +drop_db() void
    }
    
    %% ========== BACKEND ENDPOINTS ==========
    class DocumentsEndpoint {
        +list_documents(notebook, db) dict
        +upload_document(file, notebook, db) dict
        +get_document(document_id, db) dict
    }
    
    class SummariesEndpoint {
        +generate_document_summary(request, db) dict
        +get_document_summary(document_id, db) dict
    }
    
    class ChatEndpoint {
        +chat_with_document(request, db) dict
        +generate_questions(document_id, num_questions, db) dict
    }
    
    class NotebooksEndpoint {
        +list_notebooks() dict
    }
    
    %% ========== BACKEND CORE ==========
    class Settings {
        +String API_V1_STR
        +List~String~ BACKEND_CORS_ORIGINS
        +String DATABASE_URL
        +String GROQ_API_KEY
        +String GROQ_MODEL
        +Integer MAX_FILE_SIZE
    }
    
    class FastAPIApp {
        +String title
        +String version
        +on_event_startup()
        +include_routers()
    }
    
    %% ========== FRONTEND COMPONENTS ==========
    class App {
        -String currentView
        -Document selectedDocument
        -String selectedNotebook
        +handleDocumentSelect(doc)
        +render()
    }
    
    class Header {
        +onShowDocuments Function
        +render()
    }
    
    class DocumentList {
        -List~Document~ documents
        -Boolean loading
        -String searchTerm
        -String selectedNotebook
        +loadDocuments()
        +formatDate(dateString) String
        +onDocumentSelect(doc)
        +onBack()
    }
    
    class MainContent {
        +Document uploadedDocument
        +String selectedNotebook
        +onDocumentUpload Function
        +render()
    }
    
    class FileUpload {
        -File selectedFile
        -Boolean uploading
        -Number uploadProgress
        +onDrop(files)
        +handleUpload()
        +onFileUpload Function
    }
    
    class DocumentViewer {
        -Document document
        -Number activeTab
        -String summary
        -List~Message~ chatHistory
        -List~String~ questions
        +handleGenerateSummary()
        +handleSendMessage()
        +handleGenerateQuestions()
    }
    
    class Sidebar {
        +String selectedNotebook
        +onNotebookSelect Function
        +render()
    }
    
    class ApiService {
        -AxiosInstance apiClient
        +uploadDocument(file, notebook) Promise
        +getDocuments(notebook) Promise
        +getDocument(id) Promise
        +generateSummary(id) Promise
        +getSummary(id) Promise
        +askQuestion(id, question) Promise
        +generateStudyQuestions(id, num) Promise
    }
    
    %% ========== RELACIONES ==========
    Document --> NotebookType : uses
    
    DocumentsEndpoint --> Document : manages
    DocumentsEndpoint --> DatabaseService : uses
    
    SummariesEndpoint --> Document : reads
    SummariesEndpoint --> LLMService : uses
    SummariesEndpoint --> DatabaseService : uses
    
    ChatEndpoint --> Document : reads
    ChatEndpoint --> LLMService : uses
    ChatEndpoint --> DatabaseService : uses
    
    LLMService --> Settings : uses
    DatabaseService --> Settings : uses
    
    FastAPIApp --> DocumentsEndpoint : includes
    FastAPIApp --> SummariesEndpoint : includes
    FastAPIApp --> ChatEndpoint : includes
    FastAPIApp --> NotebooksEndpoint : includes
    FastAPIApp --> DatabaseService : initializes
    
    App --> Header : contains
    App --> DocumentList : contains
    App --> MainContent : contains
    App --> Sidebar : contains
    
    MainContent --> FileUpload : contains
    MainContent --> DocumentViewer : contains
    
    DocumentList --> ApiService : uses
    FileUpload --> ApiService : uses
    DocumentViewer --> ApiService : uses
    
    ApiService --|> FastAPIApp : HTTP requests
```

## 🔄 Flujo de Datos Principal

```mermaid
sequenceDiagram
    participant U as Usuario
    participant FE as Frontend
    participant API as FastAPI
    participant DB as PostgreSQL
    participant AI as Groq AI
    
    %% Subir PDF
    U->>FE: Sube PDF
    FE->>API: POST /documents/upload
    API->>API: Extrae texto (PyPDF2)
    API->>API: Limpia caracteres
    API->>DB: Guarda documento
    DB-->>API: ID del documento
    API-->>FE: Documento guardado
    FE-->>U: Muestra confirmación
    
    %% Generar Resumen
    U->>FE: Click "Ver Documento"
    FE->>API: POST /summaries/generate
    API->>DB: Obtiene texto del documento
    DB-->>API: Texto completo
    API->>AI: Solicita resumen (Groq)
    AI-->>API: Resumen generado
    API->>DB: Guarda resumen
    DB-->>API: OK
    API-->>FE: Resumen
    FE-->>U: Muestra resumen
    
    %% Chat
    U->>FE: Hace pregunta
    FE->>API: POST /chat/
    API->>DB: Obtiene texto del documento
    DB-->>API: Texto completo
    API->>AI: Pregunta + Contexto (Groq)
    AI-->>API: Respuesta
    API-->>FE: Respuesta
    FE-->>U: Muestra respuesta
```

## 📁 Estructura de Carpetas

```
PDF_IA/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # 🚀 Punto de entrada FastAPI
│   │   ├── core/
│   │   │   ├── config.py           # ⚙️ Configuración (Settings)
│   │   │   └── database.py         # 🗄️ Conexión PostgreSQL
│   │   ├── models/
│   │   │   └── document.py         # 📦 Modelo Document + NotebookType
│   │   ├── services/
│   │   │   └── llm_service.py      # 🤖 Integración con Groq AI
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── api.py          # 🔗 Router principal
│   │   │       └── endpoints/
│   │   │           ├── documents.py    # 📄 CRUD documentos
│   │   │           ├── summaries.py    # 📝 Generación de resúmenes
│   │   │           ├── chat.py         # 💬 Chat con documentos
│   │   │           └── notebooks.py    # 📚 Listado de notebooks
│   ├── .env                        # 🔐 Variables de entorno
│   ├── requirements.txt            # 📦 Dependencias Python
│   └── start.sh                    # 🚀 Script de inicio
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx                 # 🏠 Componente raíz
│   │   ├── components/
│   │   │   ├── Header.jsx          # 🎯 Barra superior
│   │   │   ├── Sidebar.jsx         # 📁 Panel lateral
│   │   │   ├── MainContent.jsx     # 📄 Contenido principal
│   │   │   ├── FileUpload.jsx      # ⬆️ Subida de archivos
│   │   │   ├── DocumentViewer.jsx  # 👁️ Visor de documentos
│   │   │   └── DocumentList.jsx    # 📋 Lista de documentos
│   │   └── services/
│   │       └── api.js              # 🔌 Cliente Axios
│   ├── package.json                # 📦 Dependencias Node
│   └── vite.config.js              # ⚡ Configuración Vite
│
├── docker-compose.yml              # 🐳 PostgreSQL + Redis
├── .gitignore                      # 🚫 Archivos a ignorar
└── README.md                       # 📖 Documentación
```

## 🎯 Patrones de Diseño Utilizados

### 1. **MVC (Model-View-Controller)**
- **Model**: `Document`, `NotebookType`
- **View**: Componentes React (Frontend)
- **Controller**: Endpoints de FastAPI

### 2. **Repository Pattern**
- `DatabaseService` maneja toda la lógica de acceso a datos
- Abstrae la complejidad de SQLAlchemy

### 3. **Service Layer**
- `LLMService` encapsula la lógica de IA
- Reutilizable y testeable

### 4. **Dependency Injection**
- FastAPI usa `Depends()` para inyectar dependencias
- Ejemplo: `db: Session = Depends(get_db)`

### 5. **Component-Based Architecture**
- React divide la UI en componentes reutilizables
- Cada componente tiene una responsabilidad única

## 🔑 Tecnologías Clave

| Capa | Tecnología | Propósito |
|------|-----------|-----------|
| **Frontend** | React 18 + Vite | UI reactiva y rápida |
| **UI Components** | Material-UI (MUI) | Componentes de diseño |
| **HTTP Client** | Axios | Comunicación con API |
| **Backend** | FastAPI | API REST moderna |
| **ORM** | SQLAlchemy | Manejo de base de datos |
| **Database** | PostgreSQL 15 | Almacenamiento persistente |
| **AI** | Groq (llama-3.1-8b) | Generación de resúmenes y chat |
| **PDF Processing** | PyPDF2 | Extracción de texto |
| **Container** | Docker | PostgreSQL en contenedor |

## 📊 Métricas del Proyecto

- **Backend**: 5 endpoints, 3 servicios, 2 modelos
- **Frontend**: 7 componentes principales, 1 servicio API
- **Total líneas de código**: ~2,500 líneas
- **Dependencias Python**: 12 principales
- **Dependencias Node**: 15 principales
