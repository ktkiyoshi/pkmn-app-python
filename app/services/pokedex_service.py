from sqlalchemy.orm import Session
from app.models import Pokedex, Name
from app.utils.search_utils import create_search_word

def get_speeds_data(db: Session, name_filter: str = None):
    """速度データを取得する共通関数"""
    query = (
        db.query(
            Name.jp_name,
            Pokedex.canonical_name,
            Pokedex.popular_name,
            Pokedex.forme,
            Pokedex.forme_type,
            Pokedex.speed
        )
        .join(Name, Pokedex.poke_id == Name.id)
        .filter(Pokedex.is_canonical == 1)
    )

    if name_filter:
        query = query.filter(Name.jp_name == name_filter)

    results = query.all()

    return [
        {
            "jp_name": row.jp_name,
            "canonical_name": row.canonical_name,
            "search_word": create_search_word(row.canonical_name, row.popular_name),
            "forme": row.forme,
            "forme_type": row.forme_type,
            "speed": row.speed
        }
        for row in results
    ]