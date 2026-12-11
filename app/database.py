import os
from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
engine = create_engine(
    os.getenv("KIDS_DATABASE", f"sqlite:///{(DATA / 'shop.sqlite3').as_posix()}"),
    connect_args={"check_same_thread": False},
)

@event.listens_for(engine, "connect")
def configure_sqlite(connection, _):
    connection.execute("PRAGMA foreign_keys=ON")
    connection.execute("PRAGMA busy_timeout=5000")

Session = sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

def db_session():
    with Session() as db:
        yield db
