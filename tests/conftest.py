import pytest
import requests

API = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Create a cart before the test
    response = requests.post(
        f"{API}/carts",
        timeout=10
    )

    assert response.status_code in (200, 201)

    cart_id = response.json()["id"]

    # Give the cart ID to the test
    yield cart_id

    # Delete the cart after the test
    cleanup_response = requests.delete(
        f"{API}/carts/{cart_id}",
        timeout=10
    )

    assert cleanup_response.status_code in (200, 204)

import sqlite3
from pathlib import Path



@pytest.fixture
def db():
    db_path = Path(__file__).parent.parent / "data" / "shop.db"

    connection = sqlite3.connect(
        db_path.resolve().as_uri() + "?mode=ro",
        uri=True
    )

    try:
        yield connection
    finally:
        connection.close()
