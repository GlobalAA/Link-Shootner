from datetime import datetime, timedelta

from src.enums import TimeLive


def transform_time(l_time: TimeLive) -> datetime:
    now = datetime.now()

    match l_time:
        case TimeLive.ONE_HOUR:
            return now + timedelta(hours=1)
        case TimeLive.TWO_HOUR:
            return now + timedelta(hours=2)
        case TimeLive.THREE_HOUR:
            return now + timedelta(hours=1)
        case _:
            return now + timedelta(hours=1)
