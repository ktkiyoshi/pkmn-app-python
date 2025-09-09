from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class NameSchema(BaseModel):
    id: int
    jp_name: str
    en_name: Optional[str] = None
    ge_name: Optional[str] = None
    fr_name: Optional[str] = None
    kr_name: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    # Pydantic v2: ORMオブジェクトからの生成を有効化
    model_config = {"from_attributes": True}
