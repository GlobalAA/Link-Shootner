from datetime import datetime, timezone

from fastapi import Request
from fastapi.responses import RedirectResponse

from repository.requests.link import get_link, remove_link
from src.consts import templates


async def print_404(request: Request):
    return templates.TemplateResponse("404.html", {"request": request}, status_code=404)


async def view_link_service(link_id: str, request: Request):
    if len(link_id) < 6 or not link_id.startswith("short-"):
        return await print_404(request)

    msg, status = await get_link(link_id)

    if status != 200 or isinstance(msg, str):
        return await print_404(request)

    now = datetime.now(timezone.utc)
    m_expire = msg.time.replace(tzinfo=timezone.utc)

    if m_expire < now:
        await remove_link(msg.short_link)

        return await print_404(request)

    return RedirectResponse(msg.origin_link)
