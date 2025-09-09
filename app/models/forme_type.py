from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from app.core.database import Base


class FormeType(Base):
    __tablename__ = "forme_type"

    id = Column(Integer, primary_key=True, nullable=False, comment="ID")
    name = Column(String(10), nullable=False, comment="フォルム種別名")
    note = Column(String(30), nullable=True, comment="備考")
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