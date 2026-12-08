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
# The Function to check for notifications
def is_notified(user):
    settings = user.get("settings") or {}
    notifications = settings.get("notifications")
    return notifications is True

print("Jack:", is_notified(user1))
print("Mary:", is_notified(user2))
print("Peter:", is_notified(user3))
