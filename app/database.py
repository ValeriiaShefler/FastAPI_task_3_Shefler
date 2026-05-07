from sqlmodel import SQLModel, create_engine, Session
from config import settings
from typing import Generator

#движокдля подключения к базе данных
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,  #если режим отладки, то выводим запросы в консоль
    pool_size=15,         #открываем 15 соединений с бд
    max_overflow=15       # при нехватке можем добавить еще 15 соединений
)

def create_db_and_tables():
    #создаем таблицы в базе данных
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    #получаем сессию для работы с базой данных
    with Session(engine) as session:
        yield session