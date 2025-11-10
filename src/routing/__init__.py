from fastapi import APIRouter

from .home import router as router_home
from .view import view as router_view


def register_routers() -> APIRouter:
    router = APIRouter(
        prefix="/short/v1",
        tags=["short"],
    )

    router.include_router(router_home)

    return router


def view_routers() -> APIRouter:
    router = APIRouter(
        tags=["view"],
    )

    router.include_router(router_view)

    return router
