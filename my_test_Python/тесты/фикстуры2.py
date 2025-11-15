import pytest

@pytest.fixture
def base():
    return 10

@pytest.mark.parametrize("x", [1, -5, 3])
def test_add(base, x):
    assert base + x > 0
