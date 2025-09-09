FROM python:3.13-slim

# 作業ディレクトリ
WORKDIR /app

# uvをインストール
RUN pip install uv

# pyproject.toml と uv.lock をコピー
COPY pyproject.toml uv.lock ./

# 依存関係インストール（uv使用）
RUN uv sync --frozen --no-cache

# アプリ本体をコピー
COPY . .

# FastAPI起動
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]