import httpx
from httpx import AsyncHTTPTransport

def create_session(retries=3, backoff_factor=0.3):
    # backoff_factor and status_forcelist are ignored in httpx's simple retry
    transport = AsyncHTTPTransport(retries=retries)
    client = httpx.AsyncClient(transport=transport)
    return client

async def get_with_retry(url, **kwargs):
    # Convert timeout to float if present
    if 'timeout' in kwargs and isinstance(kwargs['timeout'], int):
        kwargs['timeout'] = float(kwargs['timeout'])
    async with create_session() as client:
        response = await client.get(url, **kwargs)
        response.raise_for_status()
        return response.json()

async def post_with_retry(url, **kwargs):
    if 'timeout' in kwargs and isinstance(kwargs['timeout'], int):
        kwargs['timeout'] = float(kwargs['timeout'])
    async with create_session() as client:
        response = await client.post(url, **kwargs)
        response.raise_for_status()
        return response.json()