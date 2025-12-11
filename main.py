from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from masteryos_core.config import settings
from app.api.endpoints import health

app = FastAPI(
    title="MasteryOS Backend",
    description="Expert AI System Backend",
    version="0.1.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(health.router, prefix="/api/v1", tags=["health"])

@app.get("/")
async def root():
    return {"message": "MasteryOS Backend API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
