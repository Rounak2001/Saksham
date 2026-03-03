from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import get_settings

settings = get_settings()

# Auto-detect database type from the URL
_url = settings.DATABASE_URL

# SQLite needs check_same_thread=False for FastAPI (multi-threaded)
# PostgreSQL does NOT accept that argument
if _url.startswith("sqlite"):
    engine = create_engine(
        _url,
        connect_args={"check_same_thread": False},
        echo=False,
    )
else:
    # PostgreSQL / Neon / any other DB
    engine = create_engine(
        _url,
        echo=False,
        pool_pre_ping=True,       # auto-reconnect stale connections
        pool_size=5,              # connection pool for production
        max_overflow=10,
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Dependency: yields a DB session and closes it after request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """Create all tables from models."""
    from app import models  # noqa: F401 – imported for side-effect of registering models
    Base.metadata.create_all(bind=engine)
