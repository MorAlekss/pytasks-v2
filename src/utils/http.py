import httpx
from httpx import AsyncClient, HTTPTransport

async def create_client(retries=3, backoff_factor=0.3):
    transport = HTTPTransport(retries=retries)
    client = AsyncClient(transport=transport)
    return client

async def get_with_retry(url, **kwargs):
    async with AsyncClient(transport=HTTPTransport(retries=3)) as client:
        response = await client.get(url, **kwargs)
        response.raise_for_status()
        return response.json()

async def post_with_retry(url, **kwargs):
    async with AsyncClient(transport=HTTPTransport(retries=3)) as client:
        response = await client.post(url, **kwargs)
        response.raise_for_status()
        return response.json()
