"""
The file that holds the logic to
initialize and connect to the database.
"""
import os

from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import DeclarativeBase, Session

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "instagram_sample.db")

# Creates the engine to connect with our database.
# Set echo=True to see every SQL statement SQLAlchemy runs
engine = create_engine(f"sqlite:///{DB_FILE}", echo=False)

# The session we use to talk to the database
session = Session(engine)


# Base is the class all of our models will extend
class Base(DeclarativeBase):
    pass


def init_db():
    """
    Creates all of the tables. models must be imported first
    so that every class is registered on Base.metadata.
    """
    
    import models
    from seed import seed_db

    Base.metadata.create_all(engine)
    with Session(engine) as session:
        if session.scalar(select(func.count()).select_from(models.User)) == 0:
            seed_db(session)
