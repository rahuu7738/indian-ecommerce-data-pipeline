from src.logger import setup_logger
from src.extractor import extract_all_tables
from src.profiler import create_profiles
from src.transformer import transform_all_tables
from src.validator import validate_tables
from src.reconciler import reconcile_tables
from src.loader import load_tables
from src.reporting import save_reports

def main():
    logger = setup_logger()
    logger.info("Indian E-commerce ETL pipeline started")

    try:
        raw_tables = extract_all_tables(logger)

        table_profile, column_profile = create_profiles(raw_tables)
        logger.info("Initial profiling completed")

        clean_tables = transform_all_tables(raw_tables, logger)

        validation = validate_tables(clean_tables)
        reconciliation = reconcile_tables(clean_tables)

        save_reports(
            table_profile, column_profile, validation, reconciliation
        )
        database_path = load_tables(clean_tables, logger)

        logger.info(
            "Validation: %s PASS, %s FAIL",
            int((validation["status"] == "PASS").sum()),
            int((validation["status"] == "FAIL").sum()),
        )
        logger.info(
            "Reconciliation: %s PASS, %s FAIL",
            int((reconciliation["status"] == "PASS").sum()),
            int((reconciliation["status"] == "FAIL").sum()),
        )
        logger.info("Pipeline completed. SQLite database: %s", database_path)

        print("\nTABLE PROFILE")
        print(table_profile.to_string(index=False))
        print("\nVALIDATION RESULTS")
        print(validation.to_string(index=False))
        print("\nRECONCILIATION RESULTS")
        print(reconciliation.to_string(index=False))

    except Exception:
        logger.exception("Pipeline failed")
        raise

if __name__ == "__main__":
    main()
