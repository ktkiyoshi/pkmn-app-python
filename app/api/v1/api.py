from fastapi import APIRouter

from app.api.v1.endpoints import pokedex

api_router = APIRouter()
api_router.include_router(pokedex.router, prefix="/pokedex", tags=["pokedex"]) 