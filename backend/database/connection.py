from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

# იქმნება ლოკალური SQLite ბაზა პროექტის საქაღალდეში
DATABASE_URL="sqlite:///vistametrics_flow.db"

engine=create_engine(DATABASE_URL, echo=False) # echo=True აჩვენებს SQL ბრძანებებს კონსოლში
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """tables automatic generation"""
    Base.metadata.create_all(bind=engine)

def get_db():
    """session open-close"""
    db=SessionLocal()
    try:
        return db
    finally:
        db.close()