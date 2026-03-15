from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://root:3306@localhost/farmacia"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)