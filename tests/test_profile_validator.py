
import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "jack",
                "settings": {"notifications": True}
            },
            True
        ),
        (
            {
                "id": 2,
                "username": "mary"
            },
            False
        ),
        (
            {
                "id": 3,
                "username": "peter",
                "settings": {}
            },
            False
        )
    ],
    ids=["jack", "mary", "peter"]
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected


def test_none_settings_returns_false():
    user = {
        "id": 4,
        "username": "christine",
        "settings": None
    }

    assert is_notified(user) is False