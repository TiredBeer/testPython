import pytest
# ⬇ параметризованная фикстура
@pytest.fixture(params=[1, 2, 3])
def x(request):
    return request.param

def test_with_fixture_param(x):
    assert x > 0