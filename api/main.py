from fastapi import FastAPI

from .routes import areas, stats, scores
from .db import engine, Base

# Create tables if not exist (for dev simplicity, usually use migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="UAE Property Intelligence API")

app.include_router(areas.router, prefix="/areas", tags=["areas"])
app.include_router(stats.router, prefix="/stats", tags=["stats"])
app.include_router(scores.router, prefix="/scores", tags=["scores"])

@app.get("/")
def read_root():
    return {"message": "Welcome to UAE Property Intelligence API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
