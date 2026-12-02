from sqlalchemy import sqlalchemy
from sqlalchemy.orm import create_engine, sessionmaker, DeclarativeBase
from dotenv import load_dotenv

import os
load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

Sessionlocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


Base = DeclarativeBase()