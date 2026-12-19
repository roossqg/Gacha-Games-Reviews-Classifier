import nltk
import pandas as pd
import string
import numpy as np
import spacy
import logging

from nltk.corpus import stopwords
from Gacha_Reviews.app.time_func import timer
from spacy.tokens import Doc
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer
from spellchecker import SpellChecker

logger = logging.getLogger(__name__)

@timer
def tokenize(df: pd.DataFrame,lemma: bool =True,caps: bool=True) -> pd.DataFrame:

    if 'content' not in list(df.columns):
        raise ValueError('dataframe does not contain ´content´ column.')

    logger.info('Loading Tokenizer and Data')

    try:
        nlp = spacy.load('en_core_web_sm',disable=['parse','ner'])
        nlp.add_pipe('sentencizer')
        
        data = df.dropna(subset=['content']).copy()

        logger.info(f'N Dropped rows: {len(df) - len(data)}')

        if caps:
            docs = list(nlp.pipe(data['content'].astype(str).str.lower().tolist()))
        else:
            docs = list(nlp.pipe(data['content'].astype(str).tolist()))

    except Exception as exc:
        raise TimeoutError(f'Problem when creating NLP pipeline: {exc}') from exc
        
    logger.info('Tokenizing Data...')

    try: 
        if lemma:
            data['word_token'] = [[token.lemma_ for token in doc] for doc in docs]

        else:
            data['word_token'] = [[token.text for token in doc] for doc in docs]

        data['sentence_token'] = [[sent.text for sent in doc.sents] for doc in docs]

    except Exception as exc:
        raise TimeoutError(f'Problem when tokenizing words or sentence: {exc}') from exc


    logger.info(f'Text data tokenized!, {data.columns},Types: {data.dtypes},N-Rows:{len(data)}')

    return data

@timer
def remove_stop_words(data: pd.DataFrame):

    if 'word_token' not in list(data.columns):
        raise ValueError('Data not contains text for correct, column: word_token')

    logger.info('Removing English and Gacha Stopwords...')

    try:
        nltk.download('stopwords')
        gacha_stopwords = ['game','games','history','story','characters','character','banner','gacha','events','update',
                                'gaming','play','player','players','mobile','phone','summon','summons','summoning',
                                'pull','pulls','pulling','roll','rolls','rolling','banners','spark','pity',
                                'rate','rates','drop','drops','graphic','meta','s','ss','star','stars','stats',
                                'stat','list','tier','level','lvl']
        
        
        stopwords_set = set(stopwords.words('english') + gacha_stopwords)
        punctuation_set = set(string.punctuation)

    except Exception as exc:
        raise TimeoutError(f'Error when loading stopwords: {exc}') from exc

    data['word_token'] = [
        [word for word in row if word not in stopwords_set and word not in punctuation_set]
        for row in data['word_token']
    ]

    logger.info('Success Removed Stopwords!...')

    return data

@timer
def correct_text(data: pd.DataFrame):

    if 'word_token' not in list(data.columns):
        raise ValueError('Column ´word token´ not found in data.')

    if 'content' not in list(data.columns):
        raise ValueError('Column ´content´ not found in data')

    if data.empty:
        raise ValueError('DataFrame is empty')

    
    logger.info('Correcting Texts...')

    try:
        spellchecker = SpellChecker(distance=1)
        nlp = spacy.load('en_core_web_sm')

        vocab = {w for review in data['word_token'] for w in review}
        unknown = spellchecker.unknown([w for w in vocab if w.isalpha()])

        mappping = {w: (spellchecker.correction(w) or w) for w in unknown}

        data['word_token'] = [[mappping.get(w,w) for w in review]
                        for review in data['word_token']]

        data['content'] = [Doc(nlp.vocab,words=re_tokens).text for re_tokens in data['word_token']]

    except Exception as exc:
        raise TimeoutError(f'Error when using Spellchecker: {exc}') from exc

    logger.info(f'Text data corrected,{data.columns},Types: {data.dtypes},N-Rows:{len(data)}')

    return data

#counts
@timer
def Word_Vector(data: pd.DataFrame,max_features: int =1000,
                min_df: int = 40,max_df: int = 3000,method: str ='bow')  -> pd.Series:


    df = data['content'].to_list()

    if 'content' not in list(data.columns):
        raise ValueError('Column ´content´ not in dataframe')

    if data.empty:
        raise ValueError('DataFrame is empty')

    invalid_data = data['content'].isna()

    if invalid_data.any():
        raise ValueError(f'Column: ´content´ contains {invalid_data.sum()} null values')

    if not data['content'].map(lambda value: isinstance(value,str)).all():
        raise TypeError('Not all values are strings')

    if method not in {'bow','tfidf'}:
        raise ValueError(f'Invalid method: {method}')

    if min_df > max_df or max_df <=0 or min_df <=0 or max_features <=0:
        raise ValueError('Parameters: min_df,max_df or max_features have incoerent values')

    if not isinstance(min_df,int) or not isinstance(max_df,int) or not isinstance(max_features,int):
        raise TypeError('Parameters: min_df,max_df or max_features are not int types')

    logger.info(f'''Generating Vectors ,
                    {{'method': {method},
                    'reviews': {len(data)},
                    'max_features': {max_features},
                    'min_df': {min_df},
                    'max_df': {max_df}}}''')

    if method == 'bow':
        try:
            bow = CountVectorizer(ngram_range=(1,3),max_features=max_features,min_df=min_df,max_df=max_df)
            X = bow.fit_transform(df)

            summ = np.asarray(X.sum(axis=0)).ravel()
            vocab = bow.get_feature_names_out()
            bow_df = pd.Series(summ,index=vocab)

            logger.info('Vectors Sucessfully Generated!')

        except Exception as exc:
            raise TimeoutError(f'Error when converting word_vector: {exc}') from  exc

        return bow_df

    elif method == 'tfidf':
        try:
            tfidf = TfidfVectorizer(ngram_range=(1,3),max_features=max_features,min_df=min_df)
            X = tfidf.fit_transform(df)

            summ = np.asarray(X.sum(axis=0)).ravel()
            vocab = tfidf.get_feature_names_out()
            tidif_df = pd.Series(summ,index=vocab)

            logger.info('Vectors Sucessfully Generated!')

        except Exception as exc:
            raise TimeoutError(f'Error when converting word_vector: {exc}') from  exc

        return tidif_df
    
        #error: not method name
