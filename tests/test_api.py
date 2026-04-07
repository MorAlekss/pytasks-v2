import sys
sys.path.insert(0, '.')
from unittest.mock import patch, MagicMock, AsyncMock
import asyncio

def test_get_user():
    with patch('src.api.users.httpx.AsyncClient') as mock_client:
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": 1, "name": "Alice"}
        mock_response.raise_for_status.return_value = None
        mock_client_instance = MagicMock()
        mock_client_instance.get = AsyncMock(return_value=mock_response)
        mock_client.return_value.__aenter__ = AsyncMock(return_value=mock_client_instance)
        mock_client.return_value.__aexit__ = AsyncMock(return_value=None)
        from src.api.users import get_user
        result = asyncio.run(get_user(1, "token123"))
        assert result["id"] == 1
        assert result["name"] == "Alice"

def test_list_products():
    with patch('src.api.products.requests.get') as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = [{"id": 1, "name": "Widget"}]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        from src.api.products import list_products
        result = list_products()
        assert len(result) == 1

test_get_user()
test_list_products()
print("all tests passed")