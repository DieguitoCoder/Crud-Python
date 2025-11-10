from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://crud_usuarios_0bpf_user:D1fM1rxJS4w51t3huEaCna8jcSAevfZg@dpg-d4933q3e5dus73ch6dvg-a.frankfurt-postgres.render.com:5432/crud_usuarios_0bpf?sslmode=require"

engine = create_engine(DATABASE_URL, echo=True)  # echo=True es para ver las queries

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
