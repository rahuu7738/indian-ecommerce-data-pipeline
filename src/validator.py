import pandas as pd
from config import PRIMARY_KEYS, FOREIGN_KEYS

def _result(check, table, issue_count, details=""):
    return {
        "check": check,
        "table": table,
        "issue_count": int(issue_count),
        "status": "PASS" if issue_count == 0 else "FAIL",
        "details": details,
    }

def validate_tables(tables):
    results = []

    # Required columns and primary-key checks.
    for table, key in PRIMARY_KEYS.items():
        df = tables[table]
        if key not in df.columns:
            results.append(_result("primary_key_column_exists", table, 1,
                                   f"Missing column: {key}"))
            continue
        missing = int(df[key].isna().sum())
        duplicates = int(df[key].duplicated(keep=False).sum())
        results.append(_result("primary_key_not_null", table, missing, key))
        results.append(_result("primary_key_unique", table, duplicates, key))

    # Foreign-key checks. Null values are allowed for nullable relationships.
    for child, child_col, parent, parent_col in FOREIGN_KEYS:
        child_df, parent_df = tables[child], tables[parent]
        if child_col not in child_df or parent_col not in parent_df:
            results.append(_result(
                "foreign_key_columns_exist", child, 1,
                f"{child}.{child_col} -> {parent}.{parent_col}"
            ))
            continue
        valid_values = set(parent_df[parent_col].dropna())
        non_null = child_df[child_col].dropna()
        orphans = int((~non_null.isin(valid_values)).sum())
        results.append(_result(
            "foreign_key_integrity", child, orphans,
            f"{child_col} -> {parent}.{parent_col}"
        ))

    # Dictionary-backed nullable checks: only fields marked 'No' are required.
    dictionary_path = None
    try:
        from config import RAW_DATA_DIR
        dictionary_path = RAW_DATA_DIR / "data_dictionary.csv"
        dictionary = pd.read_csv(dictionary_path)
        for _, row in dictionary.iterrows():
            table, column = row["table_name"], row["column_name"]
            nullable = str(row["nullable"]).strip().lower()
            if nullable == "no" and table in tables and column in tables[table]:
                missing = int(tables[table][column].isna().sum())
                results.append(_result(
                    "required_column_not_null", table, missing, column
                ))
    except FileNotFoundError:
        results.append(_result(
            "data_dictionary_available", "metadata", 1,
            "data_dictionary.csv not found; dictionary-based checks skipped"
        ))

    # Basic domain and numeric checks supported by the data dictionary.
    rules = [
        ("order_items", "quantity", lambda s: pd.to_numeric(s, errors="coerce") <= 0,
         "quantity must be > 0"),
        ("products", "price", lambda s: pd.to_numeric(s, errors="coerce") <= 0,
         "price must be > 0"),
        ("products", "cost_price", lambda s: pd.to_numeric(s, errors="coerce") <= 0,
         "cost_price must be > 0"),
        ("orders", "final_amount", lambda s: pd.to_numeric(s, errors="coerce") < 0,
         "final_amount must be >= 0"),
        ("customer_reviews", "rating", lambda s: ~pd.to_numeric(s, errors="coerce").between(1, 5),
         "rating must be between 1 and 5"),
        ("shipments", "delayed_flag", lambda s: ~pd.to_numeric(s, errors="coerce").isin([0, 1]),
         "delayed_flag must be 0 or 1"),
    ]
    for table, column, condition, description in rules:
        if column in tables[table]:
            bad = condition(tables[table][column]).fillna(True)
            results.append(_result(
                "business_rule", table, int(bad.sum()), f"{column}: {description}"
            ))

    return pd.DataFrame(results)
