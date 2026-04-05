import os
import pandas as pd

from common import (
    ConfigModel,
    load_yaml,
    load_json,
    list_json_files_in_directory,
    check_and_create_directory,
    erase_folder_content,
    get_main_root,
    save_df_to_csv,
    logger,
)


def main() -> None:

    root = get_main_root()

    root = get_main_root()
    config = load_yaml(os.path.join(os.getcwd(), 'config.yml'))
    logger.info("Configuration loaded.")
    config_model = ConfigModel.model_validate(config)

    for coin in config_model.coins:
        logger.info(f"Processing data for {coin.name} ({coin.symbol})...")

        raw_data_dir = os.path.join(root, 'data', 'raw', coin.folder_name)
        processed_data_dir = os.path.join(root, 'data', 'processed', coin.folder_name)
        check_and_create_directory(processed_data_dir)

        json_files = list_json_files_in_directory(
            raw_data_dir
            )
        
        data_frames = []

        for json_file in json_files:

            logger.info(f"Loading file: {json_file}")
            data = load_json(os.path.join(raw_data_dir, json_file))
            data: dict = data.get('chart', {}).get('result', [None])[0]

            if data is None:
                logger.warning(f"No data found in {json_file}. Skipping.")
                continue

            timestamps = data.get('timestamp', [])
            indicators: dict = data.get('indicators', {}).get('quote', [None])[0]
            highs = indicators.get('high', [])
            lows = indicators.get('low', [])
            closes = indicators.get('close', [])
            opens = indicators.get('open', [])
            volumes = indicators.get('volume', [])

            df = pd.DataFrame({
                'timestamp': pd.to_datetime(timestamps, unit='s'),
                'open': opens,
                'high': highs,
                'low': lows,
                'close': closes,
                'volume': volumes
            })

            logger.info(f"Processing file: {json_file}, rows: {len(df)}")

            data_frames.append(df)

        if data_frames:
            full_df = pd.concat(data_frames, ignore_index=True).sort_values(by='timestamp')

            erase_folder_content(processed_data_dir)

            csv_file_name = f'{coin.symbol}_data.csv'
            save_df_to_csv(full_df, os.path.join(processed_data_dir, csv_file_name))
            logger.info(f"Saved processed data to {csv_file_name}")
        else:
            logger.warning(f"No valid data found for {coin.name}. No CSV file created.")


if __name__ == '__main__':
    pass