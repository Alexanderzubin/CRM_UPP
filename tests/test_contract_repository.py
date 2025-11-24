import pytest
from datetime import date
from sqlalchemy.orm import Session

from app.repositories.contract import ContractRepository
from app.models.contract import Contract
from app.models.user import User


@pytest.fixture
def contract_repo(db_session: Session):
    """Фикстура репозитория договоров"""
    return ContractRepository(db_session)


@pytest.fixture
def user(db_session: Session):
    """Создаём тестового пользователя"""
    user = User(
        first_name='Test',
        last_name='User',
        email='user@test.com',
        password='123'
    )
    db_session.add(user)
    db_session.commit()
    return user


@pytest.fixture
def sample_contract_data(user):
    """Готовые данные договора"""
    return {
        'user_id': user.id,
        'date_of_conclusion': date(2024, 1, 10),
        'contract_number': 'CN-001',
        'client_name': 'ООО Ромашка',
        'payment_method': 'единоразово',
        'payment_date': date(2024, 1, 15),
        'payment_reminder': '7 days',
        'contract_end_date': date(2024, 12, 31),
        'files': b'filedata',
        'subject_area': 'семейное право'
    }


def test_create_contract(contract_repo, db_session, sample_contract_data):
    contract = Contract(**sample_contract_data)
    created = contract_repo.create(contract)
    db_session.commit()

    assert created.id is not None
    assert created.contract_number == 'CN-001'


def test_get_by_user(contract_repo, db_session, user, sample_contract_data):
    c = Contract(**sample_contract_data)
    db_session.add(c)
    db_session.commit()

    results = contract_repo.get_by_user(user.id)

    assert len(results) == 1
    assert results[0].client_name == 'ООО Ромашка'


def test_get_by_number(contract_repo, db_session, sample_contract_data):
    c = Contract(**sample_contract_data)
    db_session.add(c)
    db_session.commit()

    found = contract_repo.get_by_number('CN-001')

    assert found is not None
    assert found.contract_number == 'CN-001'


def test_get_last(contract_repo, db_session, sample_contract_data):
    c1 = Contract(**sample_contract_data)
    c2 = Contract(**sample_contract_data)
    c2.contract_number = 'CN-002'

    db_session.add_all([c1, c2])
    db_session.commit()

    last = contract_repo.get_last()

    assert last.contract_number == 'CN-002'


def test_get_by_client_name(contract_repo, db_session, sample_contract_data):
    c = Contract(**sample_contract_data)
    db_session.add(c)
    db_session.commit()

    found = contract_repo.get_by_client_name('Ромаш')

    assert len(found) == 1
    assert found[0].client_name == 'ООО Ромашка'


def test_get_by_date(contract_repo, db_session, sample_contract_data):
    c = Contract(**sample_contract_data)
    db_session.add(c)
    db_session.commit()

    found = contract_repo.get_by_date(date(2024, 1, 10))

    assert len(found) == 1
    assert found[0].contract_number == 'CN-001'


def test_get_by_date_range(contract_repo, db_session, sample_contract_data):
    c = Contract(**sample_contract_data)
    db_session.add(c)
    db_session.commit()

    found = contract_repo.get_by_date_range(
        start_date=date(2024, 1, 1),
        end_date=date(2024, 1, 20)
    )

    assert len(found) == 1


def test_get_by_date_range_empty(contract_repo):
    """Если диапазон дат не указан — вернётся пустой список"""
    found = contract_repo.get_by_date_range(None, None)
    assert found == []


def test_get_by_filters(contract_repo, db_session, sample_contract_data):
    """Тест сложного фильтра"""
    c1 = Contract(**sample_contract_data)

    c2 = Contract(
        user_id=sample_contract_data['user_id'],
        date_of_conclusion=date(2024, 2, 1),
        contract_number='CN-555',
        client_name='ООО Василёк',
        payment_method='рассрочка',
        payment_date=date(2024, 3, 1),
        payment_reminder='3 days',
        contract_end_date=date(2024, 12, 31),
        files=b'data2',
        subject_area='трудовое право'
    )

    db_session.add_all([c1, c2])
    db_session.commit()

    results = contract_repo.get_by_filters(
        client_name='ООО',
        payment_method=None,
        start_date=date(2024, 1, 1),
        end_date=date(2024, 2, 15)
    )

    assert len(results) == 2
