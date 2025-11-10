from fastapi import APIRouter, Request

from src.services.view_service import view_link_service

view = APIRouter()


@view.get("/{link_id}")
async def view_link(link_id: str, request: Request):
    return await view_link_service(link_id, request)
