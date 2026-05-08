from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

from app.api.routes import router
from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="AI-powered marketing task backend for PMG.",
    )
    app.include_router(router)
    Instrumentator().instrument(app).expose(app)
    return app


app = create_app()

