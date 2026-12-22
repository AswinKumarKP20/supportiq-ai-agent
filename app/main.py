from fastapi import FastAPI

app = FastAPI(
    title="SupportIQ API",
    description="AI-powered customer support and resolution verification platform",
    version = "1.0.0"
)

@app.get("/")
def home():
    return{
        "message": "Welcome to SupportIQ",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }