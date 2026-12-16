from fastapi import FastAPI, status
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI()

class BookmarkCreate(BaseModel):
    url:HttpUrl
    title: str = Field(min_length=1, max_length=100)
    tags: list[str] = Field(default_factory=list)

bookmarks_db: dict[int, dict] = {}
next_id = 1

@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.post("/bookmarks", status_code=status.HTTP_201_CREATED)
def create_bookmark(bookmark:BookmarkCreate):
    global next_id
    new_bookmark = {"id": next_id, **bookmark.model_dump()}
    bookmarks_db[next_id] = new_bookmark
    
    next_id += 1
    return new_bookmark