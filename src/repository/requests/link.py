from sqlalchemy import select

from src.repository.schemas import LinkSchema
from src.repository.schemas.pydantic.link import LinkModel
from src.utils.timelive import transform_time

from ..main import asession


async def get_link(link_id: str) -> tuple[LinkSchema | str, int]:
    async with asession() as session:
        link_find = await session.scalar(
            select(LinkSchema).where(LinkSchema.short_link == link_id)
        )

        if link_find is not None:
            return link_find, 200
        else:
            return "Not found", 404


async def create_link(link: LinkModel) -> tuple[bool, Exception | None]:
    async with asession() as session:
        try:
            time = transform_time(link.time)
            link_schema = LinkSchema(
                origin_link=link.origin_link,
                short_link=link.short_link,
                time=time,
            )

            session.add(link_schema)
            await session.commit()
            return True, None
        except Exception as e:
            return False, e


async def remove_link(link_id: str):
    async with asession() as session:
        try:
            link_find = await session.scalar(
                select(LinkSchema).where(LinkSchema.short_link == link_id)
            )

            if link_find is not None:
                await session.delete(link_find)
                await session.commit()

        except Exception:
            pass
