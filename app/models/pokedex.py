from sqlalchemy import Column, Integer, Float, String, TIMESTAMP, text
from app.core.database import Base


class Pokedex(Base):
    __tablename__ = "pokedex_gen9"

    id = Column(Integer, primary_key=True, nullable=False, comment="ID")
    poke_id = Column(Integer, nullable=False, comment="全国図鑑番号")
    sub_id = Column(Integer, nullable=True, comment="派生番号")
    is_canonical = Column(Integer, nullable=False, server_default=text("0"), comment="代表フラグ")
    canonical_name = Column(String(30), nullable=True, comment="代表名")
    popular_name = Column(String(30), nullable=True, comment="俗称")
    forme = Column(String(30), nullable=True, comment="フォルム")
    forme_type = Column(Integer, nullable=False, comment="フォルム種別")
    is_in_gen9 = Column(Integer, nullable=False, server_default=text("0"), comment="九世代登場フラグ")
    height = Column(Float, nullable=False, comment="高さ")
    weight = Column(Float, nullable=True, comment="重さ")
    type1 = Column(Integer, nullable=False, comment="タイプ1")
    type2 = Column(Integer, nullable=True, comment="タイプ2")
    ability1 = Column(Integer, nullable=True, comment="特性1")
    ability2 = Column(Integer, nullable=True, comment="特性2")
    ability3 = Column(Integer, nullable=True, comment="特性3")
    hidden_ability = Column(Integer, nullable=True, comment="隠れ特性")
    hp = Column(Integer, nullable=False, comment="HP")
    attack = Column(Integer, nullable=False, comment="攻撃")
    defense = Column(Integer, nullable=False, comment="防御")
    special_attack = Column(Integer, nullable=False, comment="特攻")
    special_defense = Column(Integer, nullable=False, comment="特防")
    speed = Column(Integer, nullable=False, comment="素早さ")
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
