import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# 1. Используем переменную окружения, если она есть, иначе — строку по умолчанию
# Это позволит коду работать и внутри Docker, и локально (если поменять db на localhost)
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://postgres:1@db:5432/advertisements"
)

# 2. Создаем движок
engine = create_engine(DATABASE_URL)

# 3. Настраиваем фабрику сессий
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# 4. Современный способ объявления Base (SQLAlchemy 2.0+)
class Base(DeclarativeBase):
    pass