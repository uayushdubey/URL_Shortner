# The Main file setup for the FastAPI
from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from backend.app.routes import link
from backend.app.db.base import Base
from backend.app.db.session import engine, SessionLocal
from backend.app.models.link import Link

app = FastAPI(title="DevURL - Open Source URL Shortener")

# Database Initialization
Base.metadata.create_all(bind=engine)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Root Endpoint
@app.get("/")
def read_root():
    return {
        "message": "API is Running",
        "status": "Success",
        "code": 200
    }

# Redirect Endpoint
@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.short_code == short_code).first()

    if not link:
        raise HTTPException(status_code=404, detail="URL not found")

    if not link.is_active:
        raise HTTPException(status_code=400, detail="Link is inactive")

    return RedirectResponse(url=link.original_url)


# Include API Routes
app.include_router(link.router)