from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# MySQL用のデータベースURL
DATABASE_URL = settings.database_url

# MySQL用のエンジン設定
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # 接続の健全性チェック
    pool_recycle=3600,   # 1時間で接続をリサイクル
    echo=True  # SQLクエリをログ出力（開発用）
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base() 