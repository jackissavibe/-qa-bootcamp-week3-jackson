
import requests

API = "https://api.practicesoftwaretesting.com"


def test_adding_product_to_cart_works(cart):

    # Get products from the API
    products_response = requests.get(
        f"{API}/products",
        timeout=10
    )

    assert products_response.status_code == 200

    products = products_response.json()
    product_id = products["data"][0]["id"]

    # Add product to cart
    response = requests.post(
        f"{API}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 2
        },
        timeout=10
    )

    assert response.status_code in (200, 201)

    # Retrieve cart contents
    cart_response = requests.get(
        f"{API}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    assert any(
        item["product_id"] == product_id
        and item["quantity"] == 2
        for item in cart_data["cart_items"]
    )


def test_missing_quantity_is_rejected(cart):

    # Get products from the API
    products_response = requests.get(
        f"{API}/products",
        timeout=10
    )

    assert products_response.status_code == 200

    products = products_response.json()
    product_id = products["data"][0]["id"]

    # Attempt to add a product without quantity
    response = requests.post(
        f"{API}/carts/{cart}",
        json={
            "product_id": product_id
        },
        headers={
            "Accept": "application/json"
        },
        timeout=10
    )

    assert response.status_code == 422

    assert "quantity" in response.text.lower()
