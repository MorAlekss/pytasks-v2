import sys
sys.path.insert(0, '.')
import asyncio
from unittest.mock import patch, MagicMock, AsyncMock

def test_get_user():
    with patch('src.api.users.requests.get') as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": 1, "name": "Alice"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        from src.api.users import get_user
        result = get_user(1, "token123")
        assert result["id"] == 1
        assert result["name"] == "Alice"

def test_list_products():
    mock_response = MagicMock()
    mock_response.json.return_value = [{"id": 1, "name": "Widget"}]
    mock_response.raise_for_status.return_value = None
    mock_client = AsyncMock()
    mock_client.get = AsyncMock(return_value=mock_response)
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=None)
    with patch('src.api.products.httpx.AsyncClient', return_value=mock_client):
        from src.api.products import list_products
        result = asyncio.run(list_products())
        assert len(result) == 1

test_get_user()
test_list_products()
print("all tests passed")
