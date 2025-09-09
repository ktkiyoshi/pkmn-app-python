from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class FormeTypeSchema(BaseModel):
    id: int
    name: str
    note: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    # Pydantic v2: ORMオブジェクトからの生成を有効化
    model_config = {"from_attributes": True}
