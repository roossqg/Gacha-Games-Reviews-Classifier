import time
from functools import wraps

import logging

logger = logging.getLogger(__name__)

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter()
        result = func(*args,**kwargs)
        end = time.perf_counter()
        logger.info(f'Process : {func.__name__}: {end - start}s')
        return result
    return wrapper