from fastapi import FastAPI
from app.routers.bookmarks import router

app = FastAPI()
app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
