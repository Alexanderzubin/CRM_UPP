from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from typing import Type, TypeVar, Generic

from app.core.logger import logger

T = TypeVar('T')


class BaseRepository(Generic[T]):
    """Базовый репозиторий с CRUD, логами и обработкой ошибок"""

    def __init__(self, db: Session, model: Type[T]):
        self.db = db
        self.model = model
        logger.info(f'Создан репозиторий для модели {model.__name__}')

    def get(self, id: int) -> T | None:
        try:
            logger.info(f'Получение {self.model.__name__} с id={id}')
            result = self.db.query(self.model).filter(self.model.id == id).first()
            if result:
                logger.info(f'{self.model.__name__} найден')
            else:
                logger.warning(f'{self.model.__name__} с id={id} не найден')
            return result
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при получении {self.model.__name__}: {exc}')
            return None

    def get_all(self) -> list[T]:
        try:
            logger.info(f'Получение всех {self.model.__name__}')
            return self.db.query(self.model).all()
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при получении всех {self.model.__name__}: {exc}')
            return []

    def create(self, obj: T) -> T | None:
        try:
            logger.info(f'Создание {self.model.__name__}: {obj}')
            self.db.add(obj)
            self.db.commit()
            self.db.refresh(obj)
            logger.info(f'{self.model.__name__} успешно создан: id={obj.id}')
            return obj
        except SQLAlchemyError as e:
            self.db.rollback()
            logger.error(f'Ошибка при создании {self.model.__name__}: {e}')
            return None

    def delete(self, obj_id: int) -> bool:
        try:
            logger.info(f'Удаление {self.model.__name__}: {obj_id}')

            obj = self.db.get(self.model, obj_id)
            if not obj:
                logger.warning(f'{self.model.__name__} с id={obj_id} не найден')
                return False

            self.db.delete(obj)
            self.db.commit()

            logger.info(f'{self.model.__name__} с id={obj_id} успешно удалён')
            return True

        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при удалении {self.model.__name__}: {exc}')
            self.db.rollback()
            return False

