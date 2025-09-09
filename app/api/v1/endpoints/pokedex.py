from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select


from app.api.deps import get_db
from app.models import Pokedex, Name
from app.schemas.pokedex import PokedexSchema, PokedexSpeedWithNameSchema
from app.services.pokedex_service import get_speeds_data
from app.utils.search_utils import create_search_word

router = APIRouter()


@router.get("/", response_model=List[PokedexSchema])
def with_pokedex_list(db: Session = Depends(get_db)):
    return db.query(Pokedex).all()


@router.get("/speeds", response_model=List[PokedexSpeedWithNameSchema])
def with_pokedex_speeds(db: Session = Depends(get_db)):
    """全ポケモンの速度データを取得"""
    return get_speeds_data(db)


@router.get("/speeds/{name}", response_model=List[PokedexSpeedWithNameSchema])
def with_pokedex_speeds_by_name(name: str, db: Session = Depends(get_db)):
    """指定された名前のポケモンの速度データを取得"""
    results = get_speeds_data(db, name)

    if not results:
        raise HTTPException(status_code=404, detail=f"Pokemon with name '{name}' not found")

    return results


@router.get("/{id}", response_model=PokedexSchema)
def with_pokedex_detail(id: int, db: Session = Depends(get_db)):
    row = db.query(Pokedex).filter(Pokedex.id == id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return row


@router.get("/sub/{poke_id}", response_model=List[PokedexSchema])
def with_pokedex_by_poke_id(poke_id: int, db: Session = Depends(get_db)):
    row = db.query(Pokedex).filter(Pokedex.poke_id == poke_id).all()
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return row