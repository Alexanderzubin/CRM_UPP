from sqlalchemy.exc import SQLAlchemyError
from app.models.user import User
from app.repositories.base import BaseRepository
from app.core.logger import logger


class UserRepository(BaseRepository[User]):
    """Репозиторий для пользователей"""

    def __init__(self, db):
        super().__init__(db, User)

    def get_by_email(self, email: str) -> User | None:
        try:
            logger.info(f'Поиск пользователя по email: {email}')
            result = (
                self.db.query(User)
                .filter(User.email == email)
                .first()
            )
            if result:
                logger.info('Пользователь найден')
            else:
                logger.warning('Пользователь не найден')
            return result
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при поиске пользователя по email "{email}": {exc}')
            return None
