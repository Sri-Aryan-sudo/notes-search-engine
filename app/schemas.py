from pydantic import BaseModel

class createNote(BaseModel):
    title:str
    content:str