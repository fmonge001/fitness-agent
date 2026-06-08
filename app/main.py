from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.config import get_settings
from app.routers import health_router

settings = get_settings()
app = FastAPI(
    title="Fitness Agent API",
    version=settings.app_version,
)

BASE_DIR = Path(__file__).resolve().parent.parent
DASHBOARD_DIR = BASE_DIR / "dashboard"

app.include_router(health_router)

if DASHBOARD_DIR.exists():
    app.mount("/dashboard", StaticFiles(directory=str(DASHBOARD_DIR)), name="dashboard")


@app.get("/")
def root() -> dict:
    return {
        "app": settings.app_name,
        "env": settings.app_env,
        "version": settings.app_version,
        "status": "running",
    }


@app.get("/app")
def app_home():
    index_file = DASHBOARD_DIR / "index.html"
    return FileResponse(index_file)
