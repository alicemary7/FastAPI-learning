from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base;
from dotenv import load_dotenv;
import os;

db_url="postgresql://postgres:AcademyRootPassword@localhost:5432/fastapi_basics"
engine=create_engine(db_url)
session=sessionmaker(autocommit = False,autoflush=False,bind=engine)
base=declarative_base()