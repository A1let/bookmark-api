from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI()


class BookmarkCreate(BaseModel):
    url: HttpUrl
    title: str = Field(min_length=1, max_length=100)
    tags: list[str] = Field(default_factory=list)


bookmarks_db: dict[int, dict] = {}
next_id = 1


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/bookmarks", status_code=status.HTTP_201_CREATED)
def create_bookmark(bookmark: BookmarkCreate):
    global next_id
    new_bookmark = {"id": next_id, **bookmark.model_dump()}
    bookmarks_db[next_id] = new_bookmark

    next_id += 1
    return new_bookmark


@app.get("/bookmarks")
def list_bookmarks(tag: str | None = None):
    if tag is not None:
        return [b for b in bookmarks_db.values() if tag in b["tags"]]
    return list(bookmarks_db.values())


@app.get("/bookmarks/{bookmark_id}")
def get_bookmark(bookmark_id: int):
    if bookmark_id not in bookmarks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found"
        )

    return bookmarks_db[bookmark_id]


@app.delete("/bookmarks/{bookmark_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bookmark(bookmark_id: int):
    if bookmark_id not in bookmarks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found"
        )
    del bookmarks_db[bookmark_id]


@app.put("/bookmarks/{bookmark_id}")
def update_bookmark(bookmark_id: int, bookmark: BookmarkCreate):
    if bookmark_id not in bookmarks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found"
        )
    bookmarks_db[bookmark_id] = {"id": bookmark_id, **bookmark.model_dump()}
    return bookmarks_db[bookmark_id]