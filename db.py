# src/db.py

import os
from sqlmodel import SQLModel, create_engine, Session

# ---------------------------------------
# MYSQL CONNECTION STRING FORMAT
# mysql+pymysql://USER:PASSWORD@HOST:PORT/DATABASE
# ---------------------------------------

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "mysql+pymysql://root:password@127.0.0.1:3306/boostly_db"
)

# create engine for MySQL
engine = create_engine(
    DATABASE_URL,
    echo=False,           # set True for SQL debug logs
    pool_pre_ping=True    # avoid MySQL timeout errors
)

def init_db():
    """
    Create all tables if they do not exist.
    Called on FastAPI startup event in main.py
    """
    SQLModel.metadata.create_all(engine)


def get_session():
    """
    Dependency for FastAPI routes.
    Provides a database session that auto-closes.
    """
    with Session(engine) as session:
        yield session
