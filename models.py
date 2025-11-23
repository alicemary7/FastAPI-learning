from sqlalchemy import Column,Integer,String,Boolean
from sqlalchemy.ext.declarative import declarative_base
from database import base;




class Table(base):
    __tablename__="fastapi_basic"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    age=Column(Integer)






