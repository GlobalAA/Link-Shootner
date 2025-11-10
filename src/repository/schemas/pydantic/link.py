from pydantic import BaseModel, Field

from src.enums import TimeLive


class LinkModel(BaseModel):
    origin_link: str = Field(..., description="Original link")
    short_link: str = Field(..., description="Short link")
    time: TimeLive = Field(..., description="Time of live")
