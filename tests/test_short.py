import pytest

from utils.short import Link


@pytest.fixture
def get_main(link):
    link = link.replace("https://", "").replace("http://", "")

    link_split = link.split("/")
    return link_split[0]


@pytest.mark.parametrize("link", ["asdaw12e", "asdggerg"])
def test_short_link_service_n(link, get_main):
    short = Link(link).short_link_service()

    assert not short


@pytest.mark.parametrize("link", ["https://example.com", "http://example.com"])
def test_short_link_service(link, get_main):
    short = Link(link).short_link_service()

    assert isinstance(short, str) and short.startswith(f"short-{get_main[:5]}")
