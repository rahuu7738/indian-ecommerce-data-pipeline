import pandas as pd


import pandas as pd

DATE_FORMATS = {
    "customer_signup_date": "%Y-%m-%d",
    "review_date": "%Y-%m-%d",
    "campaign_start_date": "%Y-%m-%d",
    "campaign_end_date": "%Y-%m-%d",
    "order_date": "%d-%m-%Y",
    "payment_date": "%Y-%m-%d",
    "product_launch_date": "%Y-%m-%d",
    "return_date": "%d-%m-%Y",
    "dispatch_date": "%Y-%m-%d",
    "expected_delivery_date": "%Y-%m-%d",
    "actual_delivery_date": "%Y-%m-%d"
}


def transform_table(df):
    """Standardise text and date columns without modifying source data."""

    result = df.copy()

    # Clean text columns.
    text_columns = result.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:
        result[column] = result[column].astype("string").str.strip()
        result[column] = result[column].replace("", pd.NA)

    # Parse dates using their known source formats.
    for column, date_format in DATE_FORMATS.items():
        if column in result.columns:
            result[column] = pd.to_datetime(
                result[column],
                format=date_format,
                errors="coerce"
            ).dt.date

    # Convert verified_purchase into a proper boolean column.
    if "verified_purchase" in result.columns:
        result["verified_purchase"] = (
            result["verified_purchase"]
            .astype("string")
            .str.lower()
            .map({"true": True, "false": False})
            .astype("boolean")
        )

    return result


def transform_all_tables(tables, logger):
    transformed = {}

    for name, df in tables.items():
        cleaned = transform_table(df)
        transformed[name] = cleaned

        logger.info(
            "Transformed %s | rows=%s",
            name,
            len(cleaned)
        )

    return transformed


def transform_all_tables(tables, logger):
    transformed = {}
    for name, df in tables.items():
        cleaned = transform_table(df)
        transformed[name] = cleaned
        logger.info("Transformed %s | rows=%s", name, len(cleaned))
    return transformed
