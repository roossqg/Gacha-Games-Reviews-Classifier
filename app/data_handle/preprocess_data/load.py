import pandas as pd
import logging

logger = logging.getLogger(__name__)

def load_data() -> pd.DataFrame:

    logger.info('Loading Data...')

    df1 = pd.read_csv("Gacha_Reviews/app/data_handle/preprocess_data/Datasets/wuwa_processed.csv")
    df2 = pd.read_csv("Gacha_Reviews/app/data_handle/preprocess_data/Datasets/zenless_processed.csv")
    df3 = pd.read_csv("Gacha_Reviews/app/data_handle/preprocess_data/Datasets/hsr_processed.csv")
    df4 = pd.read_csv("Gacha_Reviews/app/data_handle/preprocess_data/Datasets/genshin_processed.csv")
    df5 = pd.read_csv("Gacha_Reviews/app/data_handle/preprocess_data/Datasets/blue_processed.csv")

    df1['game'] = 'Wuthering Waves'
    df2['game'] = 'Zenless Zone Zero'
    df3['game'] = 'Honkai Star Rail'
    df4['game'] = 'Genshin Impact'
    df5['game'] = 'Blue Archive'

    df = pd.concat([df1,df2,df3,df4,df5])

    logger.info(f'Data Loaded Sucessfully!')
    logger.info(f'Dataset: cols: {df.columns},Types: {df.dtypes},N-Rows:{len(df)}')

    return df