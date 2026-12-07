"""One municipality's radar page: official sources, what to watch, and the pitch."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from api import content
from api.page_renderer import templates

router = APIRouter()


@router.get("", response_class=HTMLResponse, include_in_schema=False)
async def kommun_page(slug: str, request: Request) -> HTMLResponse:
    kommun = content.BY_SLUG.get(slug)
    if kommun is None:
        return templates.TemplateResponse(
            request,
            "kommun_not_found.html",
            {"slug": slug},
            status_code=404,
        )
    return templates.TemplateResponse(
        request,
        "kommun.html",
        {
            "kommun": kommun,
            "sources": content.source_links(kommun),
            "neighbours": content.neighbours(kommun),
        },
    )
