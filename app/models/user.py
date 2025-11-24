from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.base import Base


class User(Base):
    """Модель пользователя"""

    __tablename__ = 'users'

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment='Идентификатор пользователя'
    )

    first_name = Column(
        String(255),
        nullable=False,
        comment='Имя пользователя'
    )

    last_name = Column(
        String(255),
        nullable=False,
        comment='Фамилия пользователя'
    )

    email = Column(
        String(255),
        unique=True,
        nullable=False,
        comment='Email пользователя'
    )

    password = Column(
        String(255),
        nullable=False,
        comment='Хэш пароля'
    )

    contracts = relationship(
        'Contract',
        back_populates='user',
        cascade='all, delete-orphan'
    )
