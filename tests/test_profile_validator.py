import pytest
from profile_validator import is_notified


# Test data
user1 = {
    "id": 1,
    "username": "jack",
    "settings": {
        "notifications": True
    }
}

user2 = {
    "id": 2,
    "username": "mary"
}

user3 = {
    "id": 3,
    "username": "peter",
    "settings": {}
}

user4 = {
    "id": 4,
    "username": "Christine",
    "settings": None
}



@pytest.mark.parametrize(
    "user, expected, expected_exception",
    [
        (user1, True, None),
        (user2, False, None),
        (user3, False, None),
        (user4, None, AttributeError)
    ],
    ids=["jack", "mary", "peter", "Christine"]
)
def test_is_notified(user, expected, expected_exception):

    if expected_exception:
        with pytest.raises(expected_exception):
            is_notified(user)
    else:
        assert is_notified(user) is expected
