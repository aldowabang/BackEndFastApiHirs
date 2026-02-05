import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Ambil URL database dari variabel lingkungan
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# Konfigurasi database
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Membuat sesi database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Membuat basis deklaratif untuk model
Base = declarative_base()
