# This is the first reponse link for the request/response
from pydantic import BaseModel,HttpUrl

class LinkCreate(BaseModel):
    url:HttpUrl

class LinkResponse(BaseModel):
    short_url:str

    class Config: #This is for the ORM
        from_attributes=True # If input is a ORM object then take data from arttribute