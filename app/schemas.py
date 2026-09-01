from pydantic import BaseModel,Field


class CreateNote(BaseModel):
    title:str = Field(min_length=1,max_length=100)
    content:str = Field(min_length=1)

class UserRegistration(BaseModel):
    username:str=Field(min_length=1,max_length=100)
    email:str=Field(min_length=1,max_length=100)
    password:str=Field(nullable=False)




    