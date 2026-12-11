from config import REPORT_DIR

def save_reports(table_profile, column_profile, validation, reconciliation):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    table_profile.to_csv(REPORT_DIR / "table_profile.csv", index=False)
    column_profile.to_csv(REPORT_DIR / "column_profile.csv", index=False)
    validation.to_csv(REPORT_DIR / "validation_results.csv", index=False)
    reconciliation.to_csv(REPORT_DIR / "reconciliation_results.csv", index=False)
