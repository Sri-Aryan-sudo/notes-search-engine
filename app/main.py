from fastapi import FastAPI,Depends
from . import models
from .database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import or_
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

@app.get('/notes')
def getNotes(search:str|None=None,order:str="asc",sort:str|None=None,page:int=1,limit:int=10,db:Session=Depends(get_db)):
    query = db.query(models.Note)
    offset=(page-1)*limit
    if(search):
        query=query.filter( or_(models.Note.title.ilike(f"%{search}%"),models.Note.content.ilike(f"%{search}%")))
    column=models.Note.id
    if(sort=="title"):
        column=models.Note.title
        
    else:
        column=models.Note.id
        
    
    if(order=="desc"):
        query=query.order_by(column.desc())
    else:
        query=query.order_by(column.asc())
        
    query=query.offset(offset).limit(limit)
    
    notes=query.all()
    return notes

@app.get('/notes/{id}')
def getNote(id:int,db:Session=Depends(get_db)):
    note=db.query(models.Note).filter(models.Note.id==id).first()
    return note

@app.delete('/notes/{id}')
def deleteNote(id:int,db:Session=Depends(get_db)):
    note=db.query(models.Note).filter(models.Note.id==id).first()

    if(note):
        db.delete(note)
        db.commit()

        return {"message":"Note has been deleted successfully"}
    else:
        return {"message":"Note not found"}

@app.put("/update/{id}")
def updateNote(id:int,note:CreateNote,db:Session=Depends(get_db)):
    old_note=db.query(models.Note).filter(models.Note.id==id).first()

    if(old_note):
        old_note.title=note.title
        old_note.content=note.content
    else:
        return {"message":"Note not found"}
    db.add(old_note)
    db.commit()
    return old_note
    