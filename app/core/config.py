from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # MySQL設定（環境変数から読み込み、デフォルト値なし）
    mysql_host: str
    mysql_port: int = 3306
    mysql_user: str
    mysql_password: str
    mysql_database: str

    @property
    def database_url(self) -> str:
        return f"mysql+pymysql://{self.mysql_user}:{self.mysql_password}@{self.mysql_host}:{self.mysql_port}/{self.mysql_database}"

    class Config:
        env_file = ".env"
        # 余分な環境変数を許可
        extra = "ignore"


settings = Settings()