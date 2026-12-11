
import pandas as pd


def _record(check, mismatch_count, details):
    return {
        "check": check,
        "mismatch_count": int(mismatch_count),
        "status": "PASS" if mismatch_count == 0 else "FAIL",
        "details": details,
    }


def reconcile_tables(tables, tolerance=0.5):
    results = []

    # Compare each order subtotal with the sum of its order-item revenue.
    item_totals = (
        tables["order_items"]
        .groupby("order_id", dropna=False)["item_revenue"]
        .sum()
    )

    order_subtotals = tables["orders"].set_index("order_id")["subtotal"]

    compared = pd.concat(
        [
            order_subtotals.rename("order_subtotal"),
            item_totals.rename("item_revenue_total"),
        ],
        axis=1,
    )

    comparable = compared.dropna()

    mismatches = (
        (comparable["order_subtotal"] - comparable["item_revenue_total"]).abs()
        > tolerance
    )

    results.append(_record(
        "order_subtotal_vs_order_items",
        int(mismatches.sum()),
        f"Tolerance: INR {tolerance}; compared orders: {len(comparable)}"
    ))

    # Check whether item revenue matches its calculation.
    items = tables["order_items"].copy()

    expected_revenue = (
        pd.to_numeric(items["quantity"], errors="coerce")
        * pd.to_numeric(items["unit_price"], errors="coerce")
        * (
            1
            - pd.to_numeric(
                items["discount_percentage"], errors="coerce"
            ) / 100
        )
    )

    actual_revenue = pd.to_numeric(
        items["item_revenue"], errors="coerce"
    )

    bad_revenue = (
        (expected_revenue - actual_revenue).abs() > tolerance
    )

    results.append(_record(
        "order_item_revenue_formula",
        int(bad_revenue.fillna(True).sum()),
        f"Expected quantity * unit_price * (1 - discount_percentage/100); tolerance INR {tolerance}"
    ))

    # Check that payment refunds do not exceed the order amount.
    payments = tables["payments"].merge(
        tables["orders"][["order_id", "final_amount"]],
        on="order_id",
        how="left",
        validate="many_to_one"
    )

    payment_bad = (
        pd.to_numeric(payments["refund_amount"], errors="coerce")
        >
        pd.to_numeric(payments["final_amount"], errors="coerce")
        + tolerance
    )

    results.append(_record(
        "payment_refund_not_above_order_amount",
        int(payment_bad.fillna(True).sum()),
        "payments.refund_amount <= orders.final_amount"
    ))

    # Aggregate returns by order and product.
    return_totals = (
        tables["returns"]
        .groupby(["order_id", "product_id"], as_index=False)
        .agg(
            total_refund=("refund_amount", "sum")
        )
    )

    # Aggregate item revenue using the same order-product combination.
    product_item_totals = (
        tables["order_items"]
        .groupby(["order_id", "product_id"], as_index=False)
        .agg(
            total_item_revenue=("item_revenue", "sum")
        )
    )

    # Join the aggregated tables, not the original row-level tables.
    return_comparison = return_totals.merge(
        product_item_totals,
        on=["order_id", "product_id"],
        how="left",
        validate="one_to_one"
    )

    # Flag cases where total refunds exceed total item revenue.
    return_bad = (
        pd.to_numeric(
            return_comparison["total_refund"], errors="coerce"
        )
        >
        pd.to_numeric(
            return_comparison["total_item_revenue"], errors="coerce"
        )
        + tolerance
    )

    results.append(_record(
        "return_refund_not_above_item_revenue",
        int(return_bad.fillna(True).sum()),
        "Total refund per order-product <= total item revenue per order-product"
    ))

    # Check shipment chronology.
    shipments = tables["shipments"].copy()

    dispatch = pd.to_datetime(
        shipments["dispatch_date"], errors="coerce"
    )

    expected = pd.to_datetime(
        shipments["expected_delivery_date"], errors="coerce"
    )

    actual = pd.to_datetime(
        shipments["actual_delivery_date"], errors="coerce"
    )

    results.append(_record(
        "expected_delivery_not_before_dispatch",
        int((expected < dispatch).fillna(False).sum()),
        "expected_delivery_date >= dispatch_date"
    ))

    results.append(_record(
        "actual_delivery_not_before_dispatch",
        int((actual < dispatch).fillna(False).sum()),
        "actual_delivery_date >= dispatch_date; null actual dates are allowed"
    ))

    return pd.DataFrame(results)
