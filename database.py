from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Crear conexión a SQLite
engine = create_engine("sqlite:///products.db", echo=False)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()