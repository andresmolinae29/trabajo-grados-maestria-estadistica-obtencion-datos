import os
import pandas as pd

from common import (
    ConfigModel,
    load_yaml,
    get_main_root,
    save_df_to_csv,
    check_and_create_directory,
    erase_folder_content,
    check_file_exists,
    update_config_with_new_dates,
    save_config,
    logger,
)


def main() -> None:

    root = get_main_root()
    config = load_yaml(os.path.join(root, 'config.yml'))
    logger.info("Configuration loaded.")
    config_model = ConfigModel.model_validate(config)

    for coin in filter(lambda c: c.active, config_model.coins):
        logger.info(f"Processing data for {coin.name} ({coin.symbol})...")

        processed_data_dir = os.path.join(root, 'data', 'processed', coin.folder_name)
        curated_data_dir = os.path.join(root, 'data', 'curated', coin.folder_name)
        check_and_create_directory(curated_data_dir)

        curated_data_file = os.path.join(curated_data_dir, f'{coin.symbol}_curated.csv')

        if check_file_exists(curated_data_file):
            logger.info(f"Curated data for {coin.name} already exists. Skipping.")
            df_historical_data = pd.read_csv(curated_data_file, sep=';')

        else:
            df_historical_data = pd.DataFrame()

        df = pd.read_csv(os.path.join(processed_data_dir, f'{coin.symbol}_data.csv'), sep=';')
        df = pd.concat([df_historical_data, df], ignore_index=True) if not df_historical_data.empty else df

        df = df.sort_values(by=['timestamp', 'open'], ascending=[True, False]) \
            .drop_duplicates(subset=['timestamp'], keep='first') \
            .reset_index(drop=True)

        df.ffill(inplace=True)
        df.bfill(inplace=True)

        df = df.reset_index(drop=True)

        logger.info(f"Cleaned data: {len(df)} rows remaining")
        erase_folder_content(curated_data_dir)
        save_df_to_csv(df, os.path.join(curated_data_dir, f'{coin.symbol}_curated.csv'))


if __name__ == '__main__':
    pass
