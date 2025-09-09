from datetime import datetime

from pydantic import BaseModel


class TypeSchema(BaseModel):
    id: int
    name: str
    short_name: str
    color: str
    created_at: datetime
    updated_at: datetime

    # Pydantic v2: ORMオブジェクトからの生成を有効化
    model_config = {"from_attributes": True}