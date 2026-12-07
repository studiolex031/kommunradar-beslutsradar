"""The landing page: pick a municipality, see its sources, convert to the paid radar."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from api import content
from api.page_renderer import templates

router = APIRouter()


@router.get("/", response_class=HTMLResponse, include_in_schema=False)
async def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "kommuner": content.KOMMUNER,
            "county_names": list(content.COUNTIES),
        },
    )
