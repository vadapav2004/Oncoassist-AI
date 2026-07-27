from fastapi import FastAPI

app = FastAPI(
    title="OncoAssist AI",
    version="0.1.0",
    description="Clinical Decision Support Platform"
)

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
