"""Jinja2 setup shared by the public pages."""

from pathlib import Path

from fastapi.templating import Jinja2Templates

from api import content

TEMPLATES_DIR = Path(__file__).parent / "templates"

templates = Jinja2Templates(directory=TEMPLATES_DIR)
templates.env.globals["kommunradar_url"] = content.KOMMUNRADAR_URL
templates.env.globals["utm"] = content.UTM
