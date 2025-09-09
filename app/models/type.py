from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from app.core.database import Base


class Type(Base):
    __tablename__ = "types"

    id = Column(Integer, primary_key=True, nullable=False, comment="ID")
    name = Column(String(5), nullable=False, comment="タイプ名")
    short_name = Column(String(3), nullable=False, comment="短縮名")
    color = Column(String(6), nullable=False, comment="色")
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