from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from app.core.database import Base


class Move(Base):
    __tablename__ = "moves_gen9"

    id = Column(Integer, primary_key=True, nullable=False, comment="ID")
    name = Column(String(15), nullable=False, comment="技名")
    type = Column(Integer, nullable=False, comment="タイプ")
    power = Column(Integer, nullable=False, comment="威力")
    accuracy = Column(Integer, nullable=False, comment="命中率")
    pp = Column(Integer, nullable=False, comment="PP")
    class_ = Column("class", Integer, nullable=False, comment="分類")
    priority = Column(Integer, nullable=False, comment="優先度")
    is_disabled = Column(Integer, nullable=False, server_default=text("0"), comment="使用可否")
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