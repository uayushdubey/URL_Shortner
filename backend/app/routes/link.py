# FastAPI routes

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.schemas.link import LinkCreate, LinkResponse
from backend.app.models.link import Link
from backend.app.db.session import SessionLocal
from backend.app.utils.shortener import generate_short_code


# Proper router with prefix
router = APIRouter(prefix="/api/v1", tags=["Links"])


# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create Short URL
@router.post("/shorten", response_model=LinkResponse)
def create_short_url(payload: LinkCreate, db: Session = Depends(get_db)):

    # Handle collision
    short_code = generate_short_code()

    existing = db.query(Link).filter(Link.short_code == short_code).first()
    if existing:
        # regenerate once
        short_code = generate_short_code()

    link = Link(
        original_url=str(payload.url),
        short_code=short_code
    )

    db.add(link)
    db.commit()
    db.refresh(link)

    return LinkResponse(
        short_url=f"http://localhost:8000/{short_code}"
    )