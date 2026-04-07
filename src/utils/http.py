import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_session(retries=3, backoff_factor=0.3):
    session = requests.Session()
    retry = Retry(
        total=retries,
        backoff_factor=backoff_factor,
        status_forcelist=[500, 502, 503, 504]
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

def get_with_retry(url, **kwargs):
    session = create_session()
    response = session.get(url, **kwargs)
    response.raise_for_status()
    return response.json()

def post_with_retry(url, **kwargs):
    session = create_session()
    response = session.post(url, **kwargs)
    response.raise_for_status()
    return response.json()
