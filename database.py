from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://postgres:Admin*@localhost:5432/crud_usuarios"

engine = create_engine(DATABASE_URL, echo=True)  # echo=True es para ver las queries

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
