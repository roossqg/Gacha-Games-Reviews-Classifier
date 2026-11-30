import pandas as pd
import logging

from app.settings import GENSHIN_DATASET,WUWA_DATASET,HONKAI_DATASET,BLUE_DATASET,ZENLESS_DATASET

logger = logging.getLogger(__name__)

def load_data() -> pd.DataFrame:

    logger.info('Loading Data...')

    try:
        df1 = pd.read_csv(WUWA_DATASET)
        df2 = pd.read_csv(ZENLESS_DATASET)
        df3 = pd.read_csv(HONKAI_DATASET)
        df4 = pd.read_csv(GENSHIN_DATASET)
        df5 = pd.read_csv(BLUE_DATASET)

    except Exception as exc:
        raise RuntimeError(f'Error when loading datasets: {exc}') from exc

    df1['game'] = 'Wuthering Waves'
    df2['game'] = 'Zenless Zone Zero'
    df3['game'] = 'Honkai Star Rail'
    df4['game'] = 'Genshin Impact'
    df5['game'] = 'Blue Archive'

    for df_n in [df1,df2,df3,df4,df5]:

        if list(df_n.columns) != ['reviewId','content','score','at','game']:
            raise ValueError('Dataframe does not contain correct columns')

        if df_n.empty:
                raise ValueError('Data Frame is empty')
    
    df = pd.concat([df1,df2,df3,df4,df5],ignore_index=True)

    try:
        df['reviewId'] =  df['reviewId'].astype('string')
        df['content'] =  df['content'].astype('string')
        df['score'] = df['score'].astype(int)
        df['at'] = pd.to_datetime(df['at'],errors='raise')
        df['game'] = df['game'].astype('string')

    except (ValueError,TypeError,OverflowError) as exc:
        raise RuntimeError(f'Error when converting dataframe columns: {exc}') from exc


    logger.info(f'Data Loaded Sucessfully!')
    logger.info(f'Dataset: cols: {df.columns},Types: {df.dtypes},N-Rows:{len(df)}')

    return df