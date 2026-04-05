from datetime import datetime
from pydantic import BaseModel


class ConfigModel(BaseModel):
    
    coins: list['CoinModel']


class CoinModel(BaseModel):

    name: str
    folder_name: str
    symbol: str
    range: str
    api_url: str
    interval: str
    period1: datetime
    period2: datetime
