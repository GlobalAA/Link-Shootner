import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from src.app import app


@pytest_asyncio.fixture(scope="session")
async def http_client_v1():
    transport = ASGITransport(app=app)
    async with AsyncClient(
        transport=transport, base_url="http://test/short/v1"
    ) as client:
        yield client


@pytest_asyncio.fixture(scope="session")
async def http_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test/") as client:
        yield client
