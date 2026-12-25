from fastapi import FastAPI

from app.core.config import settings
from app.routers.bookmarks import router

app = FastAPI(title=settings.app_name, debug=settings.debug)
app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok", "app": settings.app_name}
