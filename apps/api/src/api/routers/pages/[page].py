"""Robots and sitemap for the public pages."""

from fastapi import APIRouter, Request, Response

from api import content

router = APIRouter()


@router.get("", include_in_schema=False)
async def seo_file(page: str, request: Request) -> Response:
    if page == "robots.txt":
        base = str(request.base_url).rstrip("/")
        return Response(
            content=f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n",
            media_type="text/plain",
        )
    if page == "sitemap.xml":
        base = str(request.base_url).rstrip("/")
        urls = ["", "/kommun", *(f"/kommun/{kommun['slug']}" for kommun in content.KOMMUNER)]
        body = "\n".join(
            f"  <url><loc>{base}{path}</loc></url>" for path in urls
        )
        return Response(
            content=(
                '<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                f"{body}\n"
                "</urlset>\n"
            ),
            media_type="application/xml",
        )
    return Response(status_code=404)
