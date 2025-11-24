from datetime import date
from typing import Any, Type, Optional

from sqlalchemy.exc import SQLAlchemyError

from app.core.logger import logger
from app.models.contract import Contract
from app.repositories.base import BaseRepository


class ContractRepository(BaseRepository[Contract]):
    """Репозиторий для договоров"""

    def __init__(self, db):
        super().__init__(db, Contract)

    def get_by_user(self, user_id: int) -> list[Contract]:
        try:
            logger.info(f'Получение всех договоров пользователя {user_id}')
            return (
                self.db.query(Contract)
                .filter(Contract.user_id == user_id)
                .all()
            )
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при получении договоров пользователя {user_id}: {exc}')
            return []

    def get_by_number(self, number: str) -> Contract | None:
        try:
            logger.info(f'Поиск договора по номеру: {number}')
            result = (
                self.db.query(Contract)
                .filter(Contract.contract_number == number)
                .first()
            )
            return result
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при поиске договора по номеру "{number}": {exc}')
            return None

    def get_last(self) -> Contract | None:
        try:
            logger.info('Получение последнего договора')
            return (
                self.db.query(Contract)
                .order_by(Contract.id.desc())
                .first()
            )
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при получении последнего договора: {exc}')
            return None

    def get_by_client_name(self, client_name: str) -> list[Contract]:
        try:
            logger.info(f'Поиск договоров по клиенту: {client_name}')
            return (
                self.db.query(Contract)
                .filter(Contract.client_name.ilike(f"%{client_name}%"))
                .all()
            )
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при поиске договоров по клиенту "{client_name}": {exc}')
            return []

    def get_by_date(self, contract_date: date) -> list[Contract]:
        try:
            logger.info(f'Поиск договоров по дате заключения: {contract_date}')
            return (
                self.db.query(Contract)
                .filter(Contract.date_of_conclusion == contract_date)
                .all()
            )
        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при поиске по дате "{contract_date}": {exc}')
            return []

    def get_by_date_range(
            self,
            start_date: date | None,
            end_date: date | None
    ) -> list[Any] | list[Type[Contract]]:
        """Поиск договоров по диапазону дат заключения"""

        try:
            logger.info(f'Поиск договоров по диапазону дат: {start_date} - {end_date}')

            query = self.db.query(Contract)

            if start_date:
                query = query.filter(Contract.date_of_conclusion >= start_date)

            if end_date:
                query = query.filter(Contract.date_of_conclusion <= end_date)

            if not start_date and not end_date:
                logger.warning('Поиск по диапазону дат вызван без указания дат')
                return []

            return query.all()

        except SQLAlchemyError as exc:
            logger.error(
                f'Ошибка при поиске по диапазону дат '
                f'{start_date} - {end_date}: {exc}'
            )
            return []

    def get_by_filters(
            self,
            client_name: Optional[str] = None,
            start_date: Optional[date] = None,
            end_date: Optional[date] = None,
            payment_method: Optional[str] = None
    ) -> list[Any] | list[Type[Contract]]:
        """Поиск договоров с фильтрами"""
        try:
            logger.info(
                f'Поиск договоров с фильтрами: '
                f'client_name={client_name}, start_date={start_date}, '
                f'end_date={end_date}, payment_method={payment_method}'
            )

            query = self.db.query(Contract)

            if client_name:
                query = query.filter(Contract.client_name.ilike(f"%{client_name}%"))

            if start_date:
                query = query.filter(Contract.date_of_conclusion >= start_date)

            if end_date:
                query = query.filter(Contract.date_of_conclusion <= end_date)

            if payment_method:
                query = query.filter(Contract.payment_method == payment_method)

            if not any([client_name, start_date, end_date, payment_method]):
                logger.warning('Поиск с фильтрами вызван без указания фильтров')
                return []

            contracts = query.all()
            logger.info(f'Найдено {len(contracts)} договоров с применёнными фильтрами')
            return contracts

        except SQLAlchemyError as exc:
            logger.error(f'Ошибка при поиске договоров с фильтрами: {exc}')
            return []
