from fastapi import APIRouter, HTTPException, status

from app.schemas.bookmark import BookmarkCreate, BookmarkRead

bookmarks_db: dict[int, dict] = {}
next_id = 1

router = APIRouter(prefix="/bookmarks", tags=["bookmarks"])


def get_bookmark_or_404(bookmark_id: int) -> dict:
    if bookmark_id not in bookmarks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found"
        )
    return bookmarks_db[bookmark_id]


@router.post("", response_model=BookmarkRead, status_code=status.HTTP_201_CREATED)
def create_bookmark(bookmark: BookmarkCreate):
    global next_id
    new_bookmark = {"id": next_id, **bookmark.model_dump()}
    bookmarks_db[next_id] = new_bookmark

    next_id += 1
    return new_bookmark


@router.get("", response_model=list[BookmarkRead])
def list_bookmarks(tag: str | None = None):
    normtag = tag.strip().lower()
    if normtag is not None:
        return [b for b in bookmarks_db.values() if normtag in b["tags"]]
    return list(bookmarks_db.values())


@router.get("/{bookmark_id}", response_model=BookmarkRead)
def get_bookmark(bookmark_id: int):

    return get_bookmark_or_404(bookmark_id)


@router.delete("/{bookmark_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bookmark(bookmark_id: int):
    get_bookmark_or_404(bookmark_id)
    del bookmarks_db[bookmark_id]


@router.put("/{bookmark_id}", response_model=BookmarkRead)
def update_bookmark(bookmark_id: int, bookmark: BookmarkCreate):
    get_bookmark_or_404(bookmark_id)
    bookmarks_db[bookmark_id] = {"id": bookmark_id, **bookmark.model_dump()}
    return bookmarks_db[bookmark_id]
