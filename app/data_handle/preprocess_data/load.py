import pandas as pd
import logging

from app.settings import GENSHIN_DATASET,WUWA_DATASET,HONKAI_DATASET,BLUE_DATASET,ZENLESS_DATASET

logger = logging.getLogger(__name__)

def load_data() -> pd.DataFrame:

    logger.info('Loading Data...')

    try:
        df1 = pd.read_csv(WUWA_DATASET)
        df2 = pd.read_csv(GENSHIN_DATASET)
        df3 = pd.read_csv(HONKAI_DATASET)
        df4 = pd.read_csv(ZENLESS_DATASET)
        df5 = pd.read_csv(BLUE_DATASET)

    except Exception as e:
        raise FileExistsError(f"It is not possible load datasets: {e}")

    df1['game'] = 'Wuthering Waves'
    df2['game'] = 'Zenless Zone Zero'
    df3['game'] = 'Honkai Star Rail'
    df4['game'] = 'Genshin Impact'
    df5['game'] = 'Blue Archive'

    df = pd.concat([df1,df2,df3,df4,df5])

    logger.info(f'Data Loaded Sucessfully!')
    logger.info(f'Dataset: cols: {df.columns},Types: {df.dtypes},N-Rows:{len(df)}')

    return df