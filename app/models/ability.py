from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from app.core.database import Base


class Ability(Base):
    __tablename__ = "abilities_gen9"

    id = Column(Integer, primary_key=True, nullable=False, comment="ID")
    name = Column(String(10), nullable=False, comment="特性名")
    effect = Column(String(100), nullable=True, comment="効果")
    generation = Column(Integer, nullable=False, comment="登場世代")
    created_at = Column(
        TIMESTAMP,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
        comment="作成日時",
    )
    updated_at = Column(
        TIMESTAMP,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        comment="更新日時",
    )