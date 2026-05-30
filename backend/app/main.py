#The Main file setup for the FastAPI
from fastapi import FastAPI  # type: ignore[import]

from backend.app.routes import link
app=FastAPI(title="DevURL- Open Source URL Shortener")

#Table Creation
from backend.app.db.base import Base
from backend.app.db.session import engine

Base.metadata.create_all(bind=engine)
#Defining the root endpoint
@app.get("/")
def read_root():
    return {"message":"API is Running",
            "Status":"Success",
            "Code":200}
app.include_router(link.router)