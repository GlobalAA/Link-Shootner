import pytest
import pytest_asyncio
from httpx import AsyncClient, Response

from enums import TimeLive


@pytest_asyncio.fixture
async def create_fix(http_client_v1: AsyncClient, link: str):
    r = await http_client_v1.post(
        "/create",
        json={
            "origin_link": link,
            "timelive": TimeLive.ONE_HOUR.value,
            "test_mode": True,
        },
    )

    yield r, r.json()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "link",
    ["https://www.youtube.com/", "https://google.com"],
)
async def test_create_service_positive(create_fix: tuple[Response, dict]):
    r, json_r = create_fix

    assert r.status_code == 200
    assert json_r.get("status", None)
    assert json_r.get("link", None)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "link",
    ["asdasdasd", "https//google.com"],
)
async def test_create_service_bad_request(create_fix: tuple[Response, dict]):
    r, json_r = create_fix

    assert r.status_code == 500
    assert not json_r.get("status", None)
    assert not json_r.get("link", None)
