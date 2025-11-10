from fastapi import Request
from fastapi.responses import JSONResponse

from src.enums import TimeLive
from src.repository.requests.link import create_link
from src.repository.schemas.pydantic.link import LinkModel
from src.utils.short import Link


async def create_service(
    origin_link: str, timelive: TimeLive, request: Request, test_mode: bool = False
) -> JSONResponse:
    link = Link(origin_link).short_link_service()

    if isinstance(link, bool):
        return JSONResponse(status_code=500, content={"message": "Invalid link"})

    response_link = f"{request.base_url}{link}"

    if not test_mode:
        status, e = await create_link(
            LinkModel(
                origin_link=origin_link,
                short_link=link,
                time=timelive,
            )
        )
    else:
        status, e = True, None

    if not e and not status:
        return JSONResponse(status_code=500, content={"message": e})

    return JSONResponse(
        status_code=200,
        content={"link": response_link, "time": timelive.value, "status": True},
    )
