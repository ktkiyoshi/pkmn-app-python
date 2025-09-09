from sqlalchemy import Column, Integer, String, TIMESTAMP, text
from app.core.database import Base


class Name(Base):
    __tablename__ = "names"

    id = Column(Integer, primary_key=True, nullable=False, comment="ID")
    jp_name = Column(String(10), nullable=False, comment="日本語名")
    en_name = Column(String(15), nullable=True, comment="英語名")
    ge_name = Column(String(15), nullable=True, comment="ドイツ語名")
    fr_name = Column(String(15), nullable=True, comment="フランス語名")
    kr_name = Column(String(10), nullable=True, comment="韓国語名")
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