import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Use DATABASE_URL env var (e.g. postgres:///...) when provided, otherwise fall back to sqlite for
# quick local development. For PostgreSQL, set DATABASE_URL to something like:
# postgresql://user:password@localhost:5432/internfinder
DATABASE_URL = os.environ.get("DATABASE_URL")

if DATABASE_URL:
	engine = create_engine(DATABASE_URL)
else:
	# sqlite fallback
	SQLALCHEMY_DATABASE_URL = "sqlite:///./internfinder.db"
	engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
