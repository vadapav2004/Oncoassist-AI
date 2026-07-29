from fastapi import FastAPI

from app.api.v1.router import api_router

app = FastAPI(
    title="OncoAssist AI",
    version="0.1.0",
    description="Clinical Decision Support Platform"
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "message": "Welcome to OncoAssist AI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
