import httpx

BASE_URL = "https://api.example.com"

async def get_user(user_id, token):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/users/{user_id}",
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.json()

async def create_user(data, token):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{BASE_URL}/users",
            json=data,
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.json()

async def update_user(user_id, data, token):
    async with httpx.AsyncClient() as client:
        response = await client.put(
            f"{BASE_URL}/users/{user_id}",
            json=data,
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.json()

async def delete_user(user_id, token):
    async with httpx.AsyncClient() as client:
        response = await client.delete(
            f"{BASE_URL}/users/{user_id}",
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.status_code
