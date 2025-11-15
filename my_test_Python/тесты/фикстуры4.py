import pytest

@pytest.fixture(params=[[], ["admin"]])
def user_list(request):
    return request.param.copy()

@pytest.mark.parametrize("new_user", ["alice", "bob"])
def test_add_user(user_list, new_user):
    print(user_list, new_user, "GOOOOOOOOOOOOOOOOOOOOOL")
    user_list.append(new_user)
    assert new_user in user_list
