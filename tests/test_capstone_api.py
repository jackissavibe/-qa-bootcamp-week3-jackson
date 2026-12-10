
import pytest
import requests

API = "https://api.practicesoftwaretesting.com"


@pytest.mark.parametrize("quantity", [1, 2, 5])
def test_complete_cart_workflow(cart, quantity):
    # Get available products
    products_response = requests.get(
        f"{API}/products",
        timeout=10
    )

    assert products_response.status_code == 200

    products = products_response.json()
    product_id = products["data"][0]["id"]

    # Add the product to the newly created cart
    add_response = requests.post(
        f"{API}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": quantity
        },
        timeout=10
    )

    assert add_response.status_code == 200
    assert add_response.json()["result"] == "item added or updated"

    # Retrieve the cart
    cart_response = requests.get(
        f"{API}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    # Verify the cart ID
    assert cart_data["id"] == cart

    # Verify the correct product and quantity were stored
    assert any(
        item["product_id"] == product_id
        and item["quantity"] == quantity
        for item in cart_data["cart_items"]
    )


def test_delete_cart():
    cart_id = None
    cart_deleted = False

    try:
        # Create a new cart
        create_response = requests.post(
            f"{API}/carts",
            timeout=10
        )

        assert create_response.status_code == 201

        cart_id = create_response.json()["id"]

        # Delete the cart
        delete_response = requests.delete(
            f"{API}/carts/{cart_id}",
            timeout=10
        )

        assert delete_response.status_code == 204
        cart_deleted = True

        # Try to retrieve the deleted cart
        get_response = requests.get(
            f"{API}/carts/{cart_id}",
            timeout=10
        )

        assert get_response.status_code == 404

    finally:
        # Clean up if the test did not successfully delete the cart
        if cart_id and not cart_deleted:
            cleanup_response = requests.delete(
                f"{API}/carts/{cart_id}",
                timeout=10
            )

            assert cleanup_response.status_code in (204, 404)
