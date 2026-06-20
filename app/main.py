from fastapi import FastAPI,Depends
from . import models
from .database import Base,engine,get_db
from sqlalchemy.orm import Session
from .schemas import CreateNote

app=FastAPI()

@app.get('/')
def home():
    return {"message": "HELLO WORLD"}

@app.post('/notes')
def createNotes(note:CreateNote,db: Session=Depends(get_db)):
    new_note=models.Note(
        title= note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return {"message":"Notes created"}