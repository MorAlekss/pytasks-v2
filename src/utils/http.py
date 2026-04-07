import httpx


def create_session(retries=3, backoff_factor=0.3):
    return httpx.AsyncClient()


async def get_with_retry(url, **kwargs):
    async with create_session() as session:
        response = await session.get(url, **kwargs)
        response.raise_for_status()
        return response.json()


async def post_with_retry(url, **kwargs):
    async with create_session() as session:
        response = await session.post(url, **kwargs)
        response.raise_for_status()
        return response.json()
