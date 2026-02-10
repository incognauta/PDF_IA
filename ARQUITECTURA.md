# 🏗️ Arquitectura del Sistema PDF_IA

## Vista General de la Arquitectura

```
┌─────────────────────────────────────────────────────────────────┐
│                        👤 USUARIO                                │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│                   🎨 CAPA DE PRESENTACIÓN                        │
│                      (React Frontend)                            │
│  ┌──────────┐  ┌─────────────┐  ┌───────────────┐              │
│  │  Header  │  │ DocumentList│  │ DocumentViewer│              │
│  └──────────┘  └─────────────┘  └───────────────┘              │
│  ┌──────────┐  ┌─────────────┐  ┌───────────────┐              │
│  │ Sidebar  │  │ MainContent │  │  FileUpload   │              │
│  └──────────┘  └─────────────┘  └───────────────┘              │
│                        │                                         │
│                   ApiService (Axios)                             │
└───────────────────────┬─────────────────────────────────────────┘
                        │ HTTP/REST
                        │ localhost:8001
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                   ⚙️ CAPA DE APLICACIÓN                         │
│                     (FastAPI Backend)                            │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                    API Endpoints                        │    │
│  │  /documents  /summaries  /chat  /notebooks             │    │
│  └──────────────────┬──────────────────────────────────────┘    │
│                     │                                            │
│  ┌─────────────────┴──────────────────────────────────────┐    │
│  │                Business Logic Layer                     │    │
│  │  ┌────────────┐  ┌────────────┐  ┌─────────────┐      │    │
│  │  │ Document   │  │ LLM        │  │ Database    │      │    │
│  │  │ Processing │  │ Service    │  │ Service     │      │    │
│  │  └────────────┘  └────────────┘  └─────────────┘      │    │
│  └──────────────────┬──────────────────────────────────────┘    │
└────────────────────┬┴──────────────────────────────────────────┘
                     │                │
        ┌────────────┴─────┐   ┌─────┴──────────┐
        │                  │   │                 │
        ▼                  ▼   ▼                 │
┌───────────────┐   ┌──────────────┐   ┌────────┴────────┐
│  🗄️ DATOS     │   │  🤖 IA       │   │  📁 ARCHIVOS    │
│               │   │              │   │                 │
│  PostgreSQL   │   │   Groq AI    │   │  PDFs          │
│   (Docker)    │   │  (llama-3.1) │   │  /data/        │
│  puerto 5433  │   │    Cloud     │   │                 │
└───────────────┘   └──────────────┘   └─────────────────┘
```

## 🔄 Flujo de Ejecución: Subir y Resumir PDF

```
┌─────┐                                                      
│ 👤  │  1. Usuario sube PDF                                
└──┬──┘                                                      
   │                                                         
   ▼                                                         
┌──────────────┐  2. POST /documents/upload                 
│  FileUpload  ├─────────────────────────┐                 
└──────────────┘                         │                 
                                         ▼                 
                              ┌──────────────────────┐     
                              │ DocumentsEndpoint    │     
                              │  - Valida PDF        │     
                              │  - Extrae texto      │◄───┐
                              │  - Limpia caracteres │    │
                              └──────┬───────────────┘    │
                                     │                     │
                                     │ 3. Guarda           │
                                     ▼                     │
                              ┌──────────────┐            │
                              │ PostgreSQL   │            │
                              │  Document    │            │
                              └──────┬───────┘            │
                                     │                     │
                                     │ 4. Retorna ID       │
                                     ▼                     │
┌──────────────┐  5. Muestra documento                    │
│DocumentViewer│◄─────────────────────────────────────────┘
└──────┬───────┘                                           
       │                                                    
       │ 6. Auto-genera resumen                            
       ▼                                                    
┌──────────────────┐  7. POST /summaries/generate          
│ generateSummary()├────────────────────────┐              
└──────────────────┘                        │              
                                            ▼              
                              ┌──────────────────────┐     
                              │ SummariesEndpoint    │     
                              │  - Obtiene texto     │     
                              └──────┬───────────────┘     
                                     │                     
                                     │ 8. Solicita resumen 
                                     ▼                     
                              ┌──────────────┐            
                              │ LLMService   │            
                              │  - Groq API  │            
                              └──────┬───────┘            
                                     │                     
                                     │ 9. Resumen          
                                     ▼                     
                              ┌──────────────┐            
                              │ PostgreSQL   │            
                              │ (actualiza)  │            
                              └──────┬───────┘            
                                     │                     
                                     │ 10. Retorna         
                                     ▼                     
┌──────────────┐  11. Muestra resumen                     
│DocumentViewer│◄─────────────────────────────────────────┘
└──────────────┘                                           
```

## 📦 Capas de la Arquitectura

### 1️⃣ **Capa de Presentación** (Frontend)
**Responsabilidad**: Interacción con el usuario
- **Tecnología**: React + Vite + Material-UI
- **Puerto**: 5173 (desarrollo)
- **Comunicación**: HTTP REST hacia backend

**Componentes principales**:
```
App (raíz)
├── Header (navegación)
├── Sidebar (notebooks)
├── MainContent
│   ├── FileUpload (subir PDFs)
│   └── DocumentViewer (ver/interactuar)
└── DocumentList (listado de documentos)
```

### 2️⃣ **Capa de Aplicación** (Backend API)
**Responsabilidad**: Lógica de negocio y orquestación
- **Tecnología**: FastAPI + Python
- **Puerto**: 8001
- **Patrón**: REST API

**Endpoints**:
```
/api/v1/documents/      → CRUD de documentos
/api/v1/summaries/      → Generación de resúmenes
/api/v1/chat/           → Chat con documentos
/api/v1/notebooks/      → Gestión de notebooks
```

### 3️⃣ **Capa de Servicios** (Business Logic)
**Responsabilidad**: Lógica específica del dominio

- **LLMService**: Interacción con Groq AI
  - `generate_summary()`
  - `answer_question()`
  - `generate_study_questions()`

- **DatabaseService**: Gestión de persistencia
  - `get_db()` - Dependency injection
  - `init_db()` - Inicialización de tablas

### 4️⃣ **Capa de Datos**
**Responsabilidad**: Persistencia y almacenamiento

- **PostgreSQL** (puerto 5433)
  - Documentos
  - Metadatos
  - Resúmenes

- **Sistema de Archivos**
  - PDFs subidos (futuro)
  - Archivos temporales

### 5️⃣ **Servicios Externos**
- **Groq AI**: Modelo llama-3.1-8b-instant
- **Docker**: Contenedor de PostgreSQL

## 🔐 Seguridad y Configuración

```
┌─────────────────────────────────────────┐
│        Variables de Entorno             │
│          (.env file)                    │
├─────────────────────────────────────────┤
│  GROQ_API_KEY                           │
│  DATABASE_URL                           │
│  BACKEND_CORS_ORIGINS                   │
│  MAX_FILE_SIZE                          │
└─────────────────────────────────────────┘
                  │
                  ▼
         ┌─────────────────┐
         │  Settings       │
         │  (Pydantic)     │
         └────────┬────────┘
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
  ┌──────────┐      ┌──────────────┐
  │ FastAPI  │      │  Services    │
  │  App     │      │  (LLM, DB)   │
  └──────────┘      └──────────────┘
```

## 🚀 Despliegue

```
Desarrollo:
  Frontend  → npm run dev     (puerto 5173)
  Backend   → ./start.sh      (puerto 8001)
  Database  → docker compose  (puerto 5433)

Producción (futuro):
  Frontend  → Build estático (Vite)
  Backend   → Docker container
  Database  → PostgreSQL en cloud
  Proxy     → Nginx
```

## 📈 Escalabilidad

**Actualmente soporta**:
- ✅ Múltiples usuarios concurrentes
- ✅ Persistencia de datos
- ✅ Procesamiento asíncrono
- ✅ Hot-reload en desarrollo

**Mejoras futuras**:
- 🔄 Redis para caché
- 🔄 Cola de tareas (Celery/RQ)
- 🔄 CDN para archivos estáticos
- 🔄 Load balancing
- 🔄 Almacenamiento en S3/MinIO

## 🔍 Patrones y Principios

### SOLID
- **S**ingle Responsibility: Cada clase tiene una responsabilidad
- **O**pen/Closed: Extensible sin modificar código existente
- **L**iskov Substitution: Interfaces consistentes
- **I**nterface Segregation: Interfaces específicas
- **D**ependency Inversion: Inyección de dependencias

### Clean Architecture
```
┌──────────────────────────────────────┐
│     Entities (Models)                │ ← Núcleo del negocio
├──────────────────────────────────────┤
│     Use Cases (Services)             │ ← Lógica de aplicación
├──────────────────────────────────────┤
│     Interface Adapters (Endpoints)   │ ← Adaptadores
├──────────────────────────────────────┤
│     Frameworks & Drivers (FastAPI)   │ ← Infraestructura
└──────────────────────────────────────┘
```
