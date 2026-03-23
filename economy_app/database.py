import os
from typing import Generator

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session

load_dotenv()

DB_URL = os.getenv("DB_URL")
engine = create_engine(DB_URL, echo=True)

Session_Maker = sessionmaker(bind=engine)

Base = declarative_base()
def get_db()->Generator[Session, None, None]:
    with Session_Maker() as session:
        yield session