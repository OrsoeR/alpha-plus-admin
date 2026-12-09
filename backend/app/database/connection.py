from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Base de datos propia de Alpha+
DB_PATH = Path(__file__).resolve().parents[2] / "alpha_plus.db"
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

# Configuración de SQLite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Sesiones para consultar y modificar la base de datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Clase base para todos los modelos
class Base(DeclarativeBase):
    pass


# Dependencia para utilizar sesiones en FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
