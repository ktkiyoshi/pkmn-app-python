from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class PokedexSchema(BaseModel):
    id: int
    poke_id: int
    sub_id: Optional[int] = None
    is_canonical: int
    canonical_name: Optional[str] = None
    popular_name: Optional[str] = None
    forme: Optional[str] = None
    forme_type: int
    is_in_gen9: int
    height: float
    weight: Optional[float] = None
    type1: int
    type2: Optional[int] = None
    ability1: Optional[int] = None
    ability2: Optional[int] = None
    ability3: Optional[int] = None
    hidden_ability: Optional[int] = None
    hp: int
    attack: int
    defense: int
    special_attack: int
    special_defense: int
    speed: int
    created_at: datetime
    updated_at: datetime

    # Pydantic v2: ORMオブジェクトからの生成を有効化
    model_config = {"from_attributes": True}


class PokedexSpeedWithNameSchema(BaseModel):
    jp_name: str
    canonical_name: Optional[str] = None
    search_word: Optional[str] = None
    forme: Optional[str] = None
    forme_type: Optional[int] = None
    speed: int

    model_config = {"from_attributes": True}

