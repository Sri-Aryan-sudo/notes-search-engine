from sqlalchemy import Column,Integer,String,Text
class note:
    id=Column(Integer, primarykey=True)
    title=Column(String, primarykey=True)
    content=Column(Text, primarykey=True)