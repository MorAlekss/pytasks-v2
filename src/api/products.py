import requests

BASE_URL = "https://api.example.com"

def get_product(product_id):
    response = requests.get(f"{BASE_URL}/products/{product_id}")
    response.raise_for_status()
    return response.json()

def list_products(category=None, limit=10):
    params = {"limit": limit}
    if category:
        params["category"] = category
    response = requests.get(f"{BASE_URL}/products", params=params)
    response.raise_for_status()
    return response.json()

def search_products(query):
    response = requests.get(
        f"{BASE_URL}/products/search",
        params={"q": query}
    )
    response.raise_for_status()
    return response.json()

def create_product(data, token):
    response = requests.post(
        f"{BASE_URL}/products",
        json=data,
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()
