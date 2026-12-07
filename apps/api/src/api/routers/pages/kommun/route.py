"""The municipality index: every covered kommun, grouped by county."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from api import content
from api.page_renderer import templates

router = APIRouter()


@router.get("", response_class=HTMLResponse, include_in_schema=False)
async def kommun_index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "kommun_index.html",
        {"counties": sorted(content.COUNTIES.items())},
    )
