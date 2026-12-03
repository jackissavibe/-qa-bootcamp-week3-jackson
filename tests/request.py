import requests

r = requests.get(
    "https://api.practicesoftwaretesting.com/products",
    timeout=10
)

data = r.json()

print("Status Code:", r.status_code)
print("Total:", data["total"])