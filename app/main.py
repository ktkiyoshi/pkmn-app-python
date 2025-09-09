from fastapi import FastAPI

from app.api.v1.api import api_router

app = FastAPI(
    title="Pokemon API",
    description="Pokemon data API",
    version="1.0.0"
)

# APIルーターの登録
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def read_root():
    return {"message": "Welcome to Pokemon API!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}