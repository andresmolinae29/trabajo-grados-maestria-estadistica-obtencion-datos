from datetime import datetime, timedelta
from pydantic import BaseModel, Field


class ConfigModel(BaseModel):

    coins: list["CoinModel"]


class CoinModel(BaseModel):

    name: str
    folder_name: str
    symbol: str
    range: str
    api_url: str
    interval: str
    period1: datetime
    period2: datetime = Field(
        default_factory=lambda: datetime.now() - timedelta(days=1), exclude=True
    )
    active: bool
