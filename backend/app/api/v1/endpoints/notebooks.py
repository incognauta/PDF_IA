from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def list_notebooks():
    """Listar todos los notebooks temáticos"""
    return {
        "message": "Notebooks temáticos",
        "notebooks": ["matematicas", "leyes", "ciencias", "general"]
    }
