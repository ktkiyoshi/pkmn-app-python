from datetime import datetime

from pydantic import BaseModel


class MoveSchema(BaseModel):
    id: int
    name: str
    type: int
    power: int
    accuracy: int
    pp: int
    class_: int
    priority: int
    is_disabled: int
    created_at: datetime
    updated_at: datetime

    # Pydantic v2: ORMオブジェクトからの生成を有効化
    model_config = {"from_attributes": True}