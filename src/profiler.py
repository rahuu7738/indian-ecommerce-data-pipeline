import pandas as pd

def profile_table(table_name, df):
    total_cells = df.shape[0] * df.shape[1]
    missing_cells = int(df.isna().sum().sum())
    summary = {
        "table_name": table_name,
        "row_count": len(df),
        "column_count": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": missing_cells,
        "missing_percentage": round(
            (missing_cells / total_cells) * 100, 2
        ) if total_cells else 0.0,
    }
    column_rows = []
    for column in df.columns:
        missing = int(df[column].isna().sum())
        column_rows.append({
            "table_name": table_name,
            "column_name": column,
            "dtype": str(df[column].dtype),
            "missing_count": missing,
            "missing_percentage": round(
                missing / len(df) * 100, 2
            ) if len(df) else 0.0,
            "distinct_count": int(df[column].nunique(dropna=True)),
        })
    return summary, column_rows

def create_profiles(tables):
    table_summaries, column_summaries = [], []
    for name, df in tables.items():
        summary, columns = profile_table(name, df)
        table_summaries.append(summary)
        column_summaries.extend(columns)
    return pd.DataFrame(table_summaries), pd.DataFrame(column_summaries)
