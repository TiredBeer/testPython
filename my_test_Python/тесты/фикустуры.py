import pytest

users = []


def add_user(name):
    users.append(name)


def get_all_users():
    return users


def clear_users():
    users.clear()


# 🔧 Фикстура, которая очищает список перед каждым тестом
@pytest.fixture(autouse=True)
def reset_user_list():
    clear_users()  # setup
    yield  # передаёт управление тесту
    clear_users()  # teardown (на всякий случай)


# 🧪 Тесты

def test_add_one_user():
    add_user("alice")
    assert get_all_users() == ["alice"]


def test_add_multiple_users():
    add_user("bob")
    add_user("carol")
    assert get_all_users() == ["bob", "carol"]


def test_list_is_empty_initially():
    assert get_all_users() == []
