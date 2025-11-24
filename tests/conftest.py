import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from app.database.base import Base
from app.core.config import settings


engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True, echo=False)

Base.metadata.create_all(engine)

SessionTesting = sessionmaker(bind=engine)


@pytest.fixture(scope='function')
def db_session():
    """Создаёт чистую БД перед каждым тестом."""

    connection = engine.connect()
    transaction = connection.begin()

    session = SessionTesting(bind=connection)

    connection.execute(text('SET FOREIGN_KEY_CHECKS = 0;'))
    for table in reversed(Base.metadata.sorted_tables):
        connection.execute(text(f'TRUNCATE TABLE {table.name};'))
    connection.execute(text('SET FOREIGN_KEY_CHECKS = 1;'))
    session.commit()

    yield session

    session.close()
    transaction.rollback()
    connection.close()
