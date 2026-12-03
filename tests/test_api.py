
import requests

def test_get_products():
    r = requests.get(
        "https://api.practicesoftwaretesting.com/products",
        timeout=10
    )
# Verify that the request was successful
    assert r.status_code == 200
# Convert the response body into JSON
    data = r.json()
 # Verify that the catalogue total is a number greater than zero
    assert isinstance(data["total"], (int, float))
    assert data["total"] > 0
# Verify that the first product has a name and a price
    assert data["data"][0]["name"]
    assert data["data"][0]["price"] is not None
