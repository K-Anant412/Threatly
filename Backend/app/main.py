from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description="Threatly - Cybersecurity Threat Detection Platform."
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CROS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Threatly API",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION
    }
    
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }