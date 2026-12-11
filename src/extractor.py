import pandas as pd
from config import RAW_DATA_DIR, DATA_FILES

def extract_csv(file_name):
    path = RAW_DATA_DIR / file_name
    if not path.is_file():
        raise FileNotFoundError(f"Required source file not found: {path}")
    try:
        return pd.read_csv(path, low_memory=False)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"Source file is empty: {file_name}") from exc
    except pd.errors.ParserError as exc:
        raise ValueError(f"Could not parse CSV: {file_name}") from exc

def extract_all_tables(logger):
    tables = {}
    for table_name, file_name in DATA_FILES.items():
        df = extract_csv(file_name)
        tables[table_name] = df
        logger.info("Extracted %-20s rows=%s columns=%s",
                    table_name, len(df), len(df.columns))
    return tables
