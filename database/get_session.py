from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

# TODO password and other sensitive info as example should be moved to env variables or config files
url_to_db = "postgresql+psycopg2://postgres:mysecretpassword@localhost:5432/postgres"

engine = create_engine(url_to_db, echo=False)

SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()


def get_session() -> Session:
    return session
