from fastapi import APIRouter
from app.api.v1.endpoints import documents, summaries, chat, notebooks

api_router = APIRouter()

# Incluir los routers de cada endpoint
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(summaries.router, prefix="/summaries", tags=["summaries"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(notebooks.router, prefix="/notebooks", tags=["notebooks"])
