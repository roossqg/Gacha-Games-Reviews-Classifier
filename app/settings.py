from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
#dir three and paths


GACHA_DATASETS = (
    BASE_DIR /
    "Gacha_Reviews" /  
    "app" /
    "data_handle" /
    "preprocess_data" /
    "Datasets"
)

if not GACHA_DATASETS.is_dir():
    raise FileNotFoundError(
    f'DIR not found: {GACHA_DATASETS}')


WUWA_DATASET = GACHA_DATASETS / "wuwa_processed.csv"
GENSHIN_DATASET = GACHA_DATASETS / "genshin_processed.csv"
ZENLESS_DATASET = GACHA_DATASETS / "zenless_processed.csv"
BLUE_DATASET = GACHA_DATASETS / "blue_processed.csv"
HONKAI_DATASET = GACHA_DATASETS / "hsr_processed.csv"


