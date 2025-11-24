from app.database.session import SessionLocal
from app.models.user import User
from app.models.contract import Contract
from app.database.engine import engine
from app.database.base import Base

Base.metadata.create_all(bind=engine)

session = SessionLocal()

user = User(
    first_name='Александр',
    last_name='Зюбин',
    email="alexanderzubin@mail.ru",
    password="12345"
)
session.add(user)
session.commit()

contract = Contract(
    contract_number='15.11.2020',
    client_name='Александр Зюбин',
    date_of_conclusion='16.12.2021',
    payment_date='13.06.2012'
)
contract.user = user
session.add(contract)
session.commit()

for c in session.query(Contract).all():
    print(c.contract_number, c.client_name, c.date_of_conclusion, c.user.first_name)
