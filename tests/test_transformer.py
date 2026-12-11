import pandas as pd
from src.transformer import transform_table

def test_transform_trims_text_and_converts_empty_to_null():
    source = pd.DataFrame({"channel": ["  Social  ", ""]})
    result = transform_table(source)
    assert result.loc[0, "channel"] == "Social"
    assert pd.isna(result.loc[1, "channel"])

def test_transform_does_not_change_source_dataframe():
    source = pd.DataFrame({"channel": ["  Social  "]})
    transform_table(source)
    assert source.loc[0, "channel"] == "  Social  "
def test_transform_parses_different_date_formats():
    source = pd.DataFrame({
        "order_date": ["16-08-2025"],
        "payment_date": ["2025-08-16"]
    })

    result = transform_table(source)

    assert str(result.loc[0, "order_date"]) == "2025-08-16"
    assert str(result.loc[0, "payment_date"]) == "2025-08-16"