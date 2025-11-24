from datetime import datetime
from sqlalchemy import Column, Integer, String, Date, LargeBinary, ForeignKey
from sqlalchemy.orm import relationship

from app.database.base import Base


class Contract(Base):
    """Модель договора"""

    __tablename__ = 'contracts'

    id = Column(
        Integer,
        autoincrement=True,
        primary_key=True,
        comment='Идентификатор договора'
    )

    user_id = Column(
        Integer,
        ForeignKey('users.id', ondelete='RESTRICT'),
        nullable=False
    )

    user = relationship('User', back_populates='contracts')

    date_of_conclusion = Column(Date, nullable=False)
    contract_number = Column(String(50))
    client_name = Column(String(250))
    payment_method = Column(String(50))
    payment_date = Column(Date, nullable=False)
    payment_reminder = Column(String(15))
    contract_end_date = Column(Date)
    files = Column(LargeBinary)
    subject_area = Column(String(255))

    def fill_from_input(
        self,
        date_of_conclusion,
        contract_number=None,
        client_name=None,
        payment_method=None,
        payment_date=None,
        payment_reminder=None,
        contract_end_date=None,
        files=None,
        subject_area=None,
    ):
        self.date_of_conclusion = to_date(date_of_conclusion)
        self.contract_number = contract_number
        self.client_name = client_name
        self.payment_method = payment_method
        self.payment_date = to_date(payment_date)
        self.payment_reminder = payment_reminder
        self.contract_end_date = to_date(contract_end_date)
        self.files = files
        self.subject_area = subject_area


def to_date(value: str):
    if not value:
        return None

    try:
        return datetime.strptime(value, '%d.%m.%Y').date()
    except ValueError:
        raise ValueError(f"Неверный формат даты '{value}'. Ожидается ДД.ММ.ГГГГ")
