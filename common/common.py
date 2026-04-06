import yaml
import logging
import os
import json
import shutil
import pandas as pd
from datetime import datetime, timedelta, date
from typing import Dict
from functools import lru_cache

from common.interfaces import ConfigModel


@lru_cache
def get_main_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


main_root = get_main_root()

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)

file_handler = logging.FileHandler(os.path.join(main_root, 'logs', f'{datetime.now().strftime("%Y%m%d")}.log'))

logger.addHandler(console_handler)
logger.addHandler(file_handler)


@lru_cache
def load_yaml(file_path: str) -> Dict:
    with open(file_path, 'r') as file:
        return yaml.safe_load(file)


def turn_dates_intervals_to_day_intervals(
    start_dt: datetime, end_dt: datetime
) -> pd.DatetimeIndex:

    days = pd.date_range(start=start_dt, end=end_dt, freq='D')

    return days


def get_pairs_of_dates_from_intervals(days_dates: pd.DatetimeIndex) -> list[tuple[datetime, datetime]]:

    return [(
        datetime(day.year, day.month, day.day, hour=0, minute=0, second=0), 
        datetime(day.year, day.month, day.day, hour=23, minute=59, second=59)) for day in days_dates
        ]


def turn_date_to_timestamp(date: str | datetime, date_format: str | None = None) -> int:

    if isinstance(date, datetime):
        return int(date.timestamp())
    
    if date_format is None:
        date_format = "%Y-%m-%d"
    
    dt = datetime.strptime(date, date_format)
    return int(dt.timestamp())


def check_and_create_directory(directory: str) -> None:
    
    os.makedirs(directory, exist_ok=True)


def save_data(response: dict, file_path: str, indent: int = 4):

    check_and_create_directory(os.path.dirname(file_path))

    with open(file_path, 'w') as file:
        json.dump(response, file, indent=indent)


def load_json(file_path: str) -> Dict:
    with open(file_path, 'r') as file:
        return json.load(file)


def list_json_files_in_directory(directory: str) -> list[str]:
    return [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]


def save_df_to_csv(df: pd.DataFrame, file_path: str):
    df.to_csv(file_path, index=False, sep=';', encoding='utf-8')


def erase_folder_content(folder_path: str) -> None:
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
    os.makedirs(folder_path, exist_ok=True)


def check_file_exists(file_path: str) -> bool:
    return os.path.isfile(file_path)


def update_config_with_new_dates(config: ConfigModel, coin_symbol: str) -> None:
    for coin in config.coins:
        if coin.symbol == coin_symbol:
            coin.period1 = coin.period2
            break


def save_config(config: ConfigModel, file_path: str) -> None:
    with open(file_path, 'w') as file:
        yaml.safe_dump(config.model_dump(), file, encoding='utf-8', allow_unicode=True)


if __name__ == '__main__':
    pass
