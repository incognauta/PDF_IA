from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import init_db
from app.api.v1.api import api_router

app = FastAPI(
    title="PDF_IA API",
    description="API para procesamiento inteligente de documentos PDF",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Inicializar base de datos al arrancar
@app.on_event("startup")
async def startup_event():
    print("🚀 Iniciando aplicación...")
    try:
        init_db()
        print("✅ Base de datos lista")
    except Exception as e:
        print(f"⚠️  Error al inicializar base de datos: {e}")
        print("💡 Asegúrate de que PostgreSQL esté corriendo: docker-compose up -d postgres")

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root():
    return {"message": "PDF_IA API - Sistema inteligente de procesamiento de documentos"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
