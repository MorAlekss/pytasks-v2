import httpx
import asyncio

def create_session(retries=3, backoff_factor=0.3):
    transport = httpx.AsyncHTTPTransport(retries=retries)
    client = httpx.AsyncClient(transport=transport)
    return client

async def _request_with_retry(client, method, url, **kwargs):
    retries = 3
    backoff_factor = 0.3
    status_forcelist = {500, 502, 503, 504}
    
    for i in range(retries + 1):
        if method == 'GET':
            response = await client.get(url, **kwargs)
        else:
            response = await client.post(url, **kwargs)
        if response.status_code not in status_forcelist:
            response.raise_for_status()
            return response.json()
        if i < retries:
            await asyncio.sleep(backoff_factor * (2 ** i))
    response.raise_for_status()
    return response.json()

async def get_with_retry(url, **kwargs):
    client = create_session()
    async with client:
        return await _request_with_retry(client, 'GET', url, **kwargs)

async def post_with_retry(url, **kwargs):
    client = create_session()
    async with client:
        return await _request_with_retry(client, 'POST', url, **kwargs)