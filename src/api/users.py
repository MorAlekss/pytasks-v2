import requests

BASE_URL = "https://api.example.com"

def get_user(user_id, token):
    response = requests.get(
        f"{BASE_URL}/users/{user_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()

def create_user(data, token):
    response = requests.post(
        f"{BASE_URL}/users",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()

def update_user(user_id, data, token):
    response = requests.put(
        f"{BASE_URL}/users/{user_id}",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()

def delete_user(user_id, token):
    response = requests.delete(
        f"{BASE_URL}/users/{user_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.status_code
