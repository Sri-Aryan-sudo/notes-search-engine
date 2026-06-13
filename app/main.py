from fastapi import FastAPI
from . import models
from .database import Base,engine

app=FastAPI()
Base.metadata.create_all(bind=engine)

@app.get('/')
def home():
    return {"message": "HELLO WORLD"}
