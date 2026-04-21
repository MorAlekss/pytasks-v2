import asyncio
import httpx


async def create_session(retries=3, backoff_factor=0.3, status_forcelist=None):
    """Create an httpx async client with retry configuration."""
    if status_forcelist is None:
        status_forcelist = [500, 502, 503, 504]
    
    transport = httpx.AsyncHTTPTransport(retries=retries)
    client = httpx.AsyncClient(
        transport=transport,
        timeout=httpx.Timeout(10.0, connect=5.0)
    )
    # Attach retry parameters to the client for use by internal helpers
    client._retry_params = {
        'retries': retries,
        'backoff_factor': backoff_factor,
        'status_forcelist': status_forcelist
    }
    return client


async def _request_with_retry(client, method, url, **kwargs):
    """Internal helper to retry a request on server errors."""
    params = client._retry_params
    retries = params['retries']
    backoff_factor = params['backoff_factor']
    status_forcelist = params['status_forcelist']
    
    for attempt in range(retries + 1):
        try:
            response = await client.request(method, url, **kwargs)
            response.raise_for_status()
            return response
        except httpx.HTTPStatusError as e:
            if e.response.status_code in status_forcelist and attempt < retries:
                wait = backoff_factor * (2 ** attempt)
                await asyncio.sleep(wait)
                continue
            raise
        except httpx.RequestError as e:
            if attempt < retries:
                wait = backoff_factor * (2 ** attempt)
                await asyncio.sleep(wait)
                continue
            raise


async def get_with_retry(url, **kwargs):
    """Make GET request with retry on server errors."""
    async with await create_session() as client:
        response = await _request_with_retry(client, "GET", url, **kwargs)
        return response.json()


async def post_with_retry(url, **kwargs):
    """Make POST request with retry on server errors."""
    async with await create_session() as client:
        response = await _request_with_retry(client, "POST", url, **kwargs)
        return response.json()