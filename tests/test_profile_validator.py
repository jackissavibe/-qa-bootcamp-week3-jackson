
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


def test_none_settings_raises_attribute_error():
    # Known bug: the validator should return False instead
    # of raising AttributeError when settings is None.
    user = {
        "id": 4,
        "username": "christine",
        "settings": None
    }

    with pytest.raises(AttributeError):
        is_notified(user)
