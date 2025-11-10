from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from src.config import config

engine = create_async_engine(
    url=config.sup_postgresql_url.get_secret_value(), echo=True
)

asession = async_sessionmaker(engine)
