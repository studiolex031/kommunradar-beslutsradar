"""The public pages: home, municipality index, per-municipality radar pages, robots and sitemap."""

import pytest
from fastapi.testclient import TestClient

from api.content import KOMMUNER

from conftest import build_app


@pytest.fixture
def client() -> TestClient:
    return TestClient(build_app())


def test_home_renders_the_pitch_and_search(client: TestClient) -> None:
    res = client.get("/")
    assert res.status_code == 200
    assert "Bevaka din kommuns beslut" in res.text
    assert "kommunradar.online" in res.text
    assert "Sundsvalls kommun" in res.text


def test_kommun_index_lists_every_kommun(client: TestClient) -> None:
    res = client.get("/kommun")
    assert res.status_code == 200
    for kommun in KOMMUNER:
        assert f"/kommun/{kommun['slug']}" in res.text


def test_kommun_page_shows_sources_and_the_pitch(client: TestClient) -> None:
    res = client.get("/kommun/sundsvall")
    assert res.status_code == 200
    assert "Kommunbevakning i Sundsvall" in res.text
    assert "sundsvall.se" in res.text
    assert "7 dagar gratis" in res.text
    assert "FAQPage" in res.text


def test_unknown_kommun_answers_404(client: TestClient) -> None:
    res = client.get("/kommun/inte-en-kommun")
    assert res.status_code == 404


def test_sitemap_covers_every_kommun(client: TestClient) -> None:
    res = client.get("/sitemap.xml")
    assert res.status_code == 200
    assert res.text.count("<loc>") == len(KOMMUNER) + 2
    assert "/kommun/kiruna" in res.text


def test_robots_names_the_sitemap(client: TestClient) -> None:
    res = client.get("/robots.txt")
    assert res.status_code == 200
    assert "Sitemap:" in res.text


def test_unknown_root_page_answers_404(client: TestClient) -> None:
    res = client.get("/inte-en-sida")
    assert res.status_code == 404
