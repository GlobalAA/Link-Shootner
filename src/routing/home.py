from fastapi import APIRouter, Body, Request

from src.enums import TimeLive
from src.services.create_service import create_service

router = APIRouter()


@router.post("/create")
async def create_link(
    request: Request,
    origin_link: str = Body(..., embed=True),
    timelive: TimeLive = Body(..., embed=True),
    test_mode: bool = Body(False, embed=True),
):
    return await create_service(origin_link, timelive, request, test_mode)
