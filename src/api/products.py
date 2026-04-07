import httpx

BASE_URL = "https://api.example.com"

async def get_product(product_id):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/products/{product_id}")
        response.raise_for_status()
        return response.json()

async def list_products(category=None, limit=10):
    params = {"limit": limit}
    if category:
        params["category"] = category
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/products", params=params)
        response.raise_for_status()
        return response.json()

async def search_products(query):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/products/search",
            params={"q": query}
        )
        response.raise_for_status()
        return response.json()

async def create_product(data, token):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{BASE_URL}/products",
            json=data,
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.json()
