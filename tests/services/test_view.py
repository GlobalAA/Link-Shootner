import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_view(http_client: AsyncClient):
    response = await http_client.get("/short-supabuaeTOq")

    assert response.status_code == 307


@pytest.mark.asyncio
async def test_view_invalid_link_id(http_client: AsyncClient):
    response = await http_client.get("/invalid")

    assert response.status_code == 404
