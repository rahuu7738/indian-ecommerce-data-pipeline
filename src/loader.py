import sqlite3
from config import DATABASE_DIR, DATABASE_PATH, PROCESSED_DATA_DIR

def load_tables(tables, logger):
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_PATH) as connection:
        for table_name, df in tables.items():
            # SQLite stores these tables as replaceable analytical outputs.
            output_path = PROCESSED_DATA_DIR / f"{table_name}.csv"
            df.to_csv(output_path, index=False)
            df.to_sql(table_name, connection, if_exists="replace", index=False)
            logger.info(
                "Loaded %-20s rows=%s | SQLite + %s",
                table_name, len(df), output_path.name
            )
    return DATABASE_PATH
