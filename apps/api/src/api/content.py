"""The municipalities the free tool covers, and the source links each page shows."""

import json
from pathlib import Path
from urllib.parse import quote_plus

KOMMUNRADAR_URL = "https://kommunradar.online"
UTM = "?utm_source=beslutsradar&utm_medium=gratisverktyg&utm_campaign=kommunsida"

DATA_PATH = Path(__file__).parent / "data" / "kommuner.json"

KOMMUNER: list[dict] = json.loads(DATA_PATH.read_text(encoding="utf-8"))
BY_SLUG: dict[str, dict] = {kommun["slug"]: kommun for kommun in KOMMUNER}

COUNTIES: dict[str, list[dict]] = {}
for _kommun in KOMMUNER:
    COUNTIES.setdefault(_kommun["county"], []).append(_kommun)

SEARCH_TOPICS = [
    ("Upphandlingar", "upphandling"),
    ("Protokoll och kallelser", "protokoll kommunfullmäktige"),
    ("Detaljplaner", "detaljplan"),
    ("Mark och bygg", "markanvisning byggstart"),
]


def search_url(website: str, query: str) -> str:
    """A Google search restricted to the municipality's own site."""
    domain = website.removeprefix("https://").removeprefix("http://")
    return f"https://www.google.com/search?q={quote_plus(f'site:{domain} {query}')}"


def source_links(kommun: dict) -> list[dict]:
    return [
        {"label": label, "url": search_url(kommun["website"], query)}
        for label, query in SEARCH_TOPICS
    ]


def neighbours(kommun: dict) -> list[dict]:
    return [k for k in COUNTIES[kommun["county"]] if k["slug"] != kommun["slug"]]
