import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Ruta local para desarrollo
DEFAULT_DB_PATH = Path(__file__).resolve().parents[2] / "alpha_plus.db"

# En Azure se utilizará la ruta persistente configurada
DB_PATH = Path(
    os.getenv("ALPHA_DATABASE_PATH", str(DEFAULT_DB_PATH))
).expanduser()

DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


class Base(DeclarativeBase):
    pass


# Dependencia para utilizar sesiones en FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
