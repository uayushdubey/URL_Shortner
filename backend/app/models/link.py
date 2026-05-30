from sqlalchemy import Column, Integer, String, DateTime,Boolean
from datetime import datetime
from backend.app.db.base import Base

class Link(Base):
    __tablename__ = "links"
    id=Column(Integer,primary_key=True,index=True)
    original_url=Column(String,nullable=False)
    short_code= Column(String, unique=True,index=True)
    created_at= Column(DateTime,default=datetime.now)
    is_active= Column(Boolean,default=True)
