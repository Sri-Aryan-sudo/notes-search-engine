from sqlalchemy import Column,Integer,String,Text,DateTime,ForeignKey
from .database import Base

class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True)
    username=Column(String,nullable=False)
    email=Column(String,nullable=False)
    password=Column(String,nullable=False)
    created_at=Column(DateTime,nullable=False)
class Note(Base):
    __tablename__="notes"
    id=Column(Integer, primary_key=True)
    title=Column(String,nullable=False)
    content=Column(Text,nullable=False)
    user_id=Column(Integer, ForeignKey(User.id))


