#FastAPI routes

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.schemas.link import LinkCreate, LinkResponse
from backend.app.models.link import Link
from backend.app.db.session import SessionLocal
from backend.app.utils.shortener import generate_short_code


router = APIRouter()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/shorten",response_model=LinkResponse)
def create_short_url(payload:LinkCreate,db:Session = Depends(get_db)):
    short_code = generate_short_code()

    link = Link(
        original_url = str(payload.url),
        short_code = short_code
    )

    db.add(link)
    db.commit()
    db.refresh(link)

    return {
        "short_url": f"http://localhost:8000/{short_code}"
    }