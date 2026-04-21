import sys
sys.path.insert(0, '.')
from unittest.mock import patch, AsyncMock, MagicMock
import asyncio

async def test_get_user():
    with patch('src.api.users.httpx.AsyncClient.get') as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {"id": 1, "name": "Alice"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        from src.api.users import get_user
        result = await get_user(1, "token123")
        assert result["id"] == 1
        assert result["name"] == "Alice"

async def test_list_products():
    with patch('src.api.products.httpx.AsyncClient.get') as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = [{"id": 1, "name": "Widget"}]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        from src.api.products import list_products
        result = await list_products()
        assert len(result) == 1

if __name__ == "__main__":
    asyncio.run(test_get_user())
    asyncio.run(test_list_products())
    print("all tests passed")
