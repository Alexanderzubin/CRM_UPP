import pytest
from sqlalchemy.orm import Session
from app.repositories.user import UserRepository
from app.models.user import User


@pytest.fixture
def user_repo(db_session: Session):
    """Фикстура репозитория пользователей"""
    return UserRepository(db_session)


@pytest.fixture
def sample_user():
    """Готовые данные пользователя"""
    return {
        'first_name': 'Ivan',
        'last_name': 'Ivanov',
        'email': 'ivan@example.com',
        'password': 'hashedpassword123'
    }


def test_create_user(user_repo: UserRepository, db_session: Session, sample_user):
    """Тест создания пользователя"""
    user = User(**sample_user)
    created = user_repo.create(user)

    assert created.id is not None
    assert created.email == sample_user["email"]

    db_session.commit()


def test_get_by_email_found(user_repo: UserRepository, db_session: Session, sample_user):
    """Тест: пользователь найден по email"""
    user = User(**sample_user)
    db_session.add(user)
    db_session.commit()

    found = user_repo.get_by_email(sample_user['email'])

    assert found is not None
    assert found.email == sample_user['email']


def test_get_by_email_not_found(user_repo: UserRepository):
    """Тест: пользователь НЕ найден"""
    result = user_repo.get_by_email('not_exists@example.com')
    assert result is None


def test_delete_user(user_repo: UserRepository, db_session: Session, sample_user):
    """Тест удаления пользователя"""
    user = User(**sample_user)
    db_session.add(user)
    db_session.commit()

    deleted = user_repo.delete(user.id)
    db_session.commit()

    assert deleted is True
    assert user_repo.get_by_email(sample_user['email']) is None

