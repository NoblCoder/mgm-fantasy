from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import sleeper, players, draft

app = FastAPI(
    title="MGM Fantasy Football API",
    description="Custom fantasy football data pipeline and analysis",
    version="0.1.0"
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(sleeper.router, prefix="/api/sleeper", tags=["Sleeper"])
app.include_router(players.router, prefix="/api/players", tags=["Players"])
app.include_router(draft.router, prefix="/api/draft", tags=["Draft"])

@app.get("/")
def read_root():
    return {
        "message": "MGM Fantasy Football API",
        "docs": "/docs",
        "version": "0.1.0"
    }

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}
