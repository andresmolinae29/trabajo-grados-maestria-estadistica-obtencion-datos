import os

from common import (
    ConfigModel,
    load_yaml, 
    turn_date_to_timestamp, 
    get_main_root,
    save_data,
    get_pairs_of_dates_from_intervals,
    turn_dates_intervals_to_day_intervals,
    erase_folder_content,
    update_config_with_new_dates,
    save_config,
    logger
)

from .session import custom_session


def main():

    root = get_main_root()
    config = load_yaml(os.path.join(root, 'config.yml'))
    logger.info("Configuration loaded.")
    config_model = ConfigModel.model_validate(config)
    
    for coin in filter(lambda c: c.active, config_model.coins):
        logger.info(f"Fetching data for {coin.name} ({coin.symbol})...")

        if any([coin.period1 is None, coin.period2 is None]):
            logger.warning(f"Missing period1 or period2 for {coin.name}. Skipping.")
            raise ValueError(f"Missing period1 or period2 for {coin.name}. Please update the config.yml file.")

        interval_days = turn_dates_intervals_to_day_intervals(coin.period1, coin.period2)

        erase_folder_content(os.path.join(root, 'data', 'raw', coin.folder_name))

        for start_dt, end_dt in get_pairs_of_dates_from_intervals(interval_days):
            logger.info(f"Fetching data for {coin.name} from {start_dt} to {end_dt}...")
            period1_ts = turn_date_to_timestamp(start_dt)
            period2_ts = turn_date_to_timestamp(end_dt)

            url = f"{coin.api_url}{coin.symbol}"

            try:
                response = custom_session.session.get(
                    url, 
                    params={
                        "period1": period1_ts, 
                        "period2": period2_ts, 
                        "interval": coin.interval
                        }
                    )
                response.raise_for_status()
                data = response.json()

                save_data(data, os.path.join(
                    root, 
                    'data', 
                    'raw', 
                    coin.folder_name,
                    f'{period1_ts}_{period2_ts}_{coin.symbol}.json')
                    )
                
                logger.info(f"Data for {coin.name} saved successfully.")
                update_config_with_new_dates(config_model, coin.symbol)
        
            except Exception as e:
                logger.error(f"Error fetching data for {coin.name}: {e}")

    save_config(config_model, os.path.join(root, 'config.yml'))
    

if __name__ == '__main__':
    pass