"""Reusable cleaning and pseudonymisation utilities for RetailPulse."""
from __future__ import annotations
import hashlib
import os
import pandas as pd

RAW_TO_STANDARD = {
    "Invoice": "invoice",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "unit_price",
    "Customer ID": "customer_id",
    "Country": "country",
}

def pseudonymise_customer(value, salt=None):
    """Return a stable SHA-256 pseudonym; null IDs remain null."""
    if pd.isna(value):
        return pd.NA
    salt = salt if salt is not None else os.getenv("RETAILPULSE_HASH_SALT", "retailpulse-educational-salt-change-before-production")
    return hashlib.sha256(f"{salt}|{str(value).strip()}".encode("utf-8")).hexdigest()

def clean_retail_data(raw: pd.DataFrame, salt=None):
    """
    Return (clean_sales, cleaning_log, returns, cancellations).
    Positive quantity/price rows are sales; negative quantities are returns;
    invoice numbers beginning C are cancellation records. Non-positive prices,
    invalid dates, missing invoice/product keys are excluded with reason counts.
    """
    df = raw.copy()
    df.columns = [str(c).strip() for c in df.columns]
    df = df.rename(columns=RAW_TO_STANDARD)
    required = list(RAW_TO_STANDARD.values())
    missing_cols = sorted(set(required) - set(df.columns))
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")

    log = []
    def record(step, before, after, reason):
        log.append({"step": step, "rows_before": int(before), "rows_after": int(after),
                    "rows_affected": int(before-after), "reason": reason})

    before = len(df)
    df["invoice"] = df["invoice"].astype("string").str.strip()
    df["stock_code"] = df["stock_code"].astype("string").str.strip()
    df["description"] = df["description"].astype("string").str.strip()
    df["country"] = df["country"].astype("string").str.strip()
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    record("type_standardisation", before, len(df), "Standardised names and parsed dates/numerics; no intentional row removal.")

    before = len(df)
    df = df.drop_duplicates()
    record("exact_duplicates", before, len(df), "Removed exact duplicate rows.")

    before = len(df)
    valid_keys = df["invoice"].notna() & df["stock_code"].notna() & df["invoice_date"].notna()
    invalid_key = df.loc[~valid_keys].copy()
    df = df.loc[valid_keys].copy()
    record("required_keys_and_date", before, len(df), "Removed rows missing invoice, stock code or valid invoice timestamp.")

    df["is_cancellation"] = df["invoice"].str.upper().str.startswith("C", na=False)
    cancellations = df.loc[df["is_cancellation"]].copy()
    non_cancel = df.loc[~df["is_cancellation"]].copy()
    record("cancellation_separation", len(df), len(non_cancel), "Separated cancellation invoices; preserved separately for audit.")

    returns = non_cancel.loc[non_cancel["quantity"] < 0].copy()
    positive = non_cancel.loc[non_cancel["quantity"] > 0].copy()
    zero_qty = non_cancel.loc[non_cancel["quantity"] == 0].copy()
    record("return_and_zero_quantity_separation", len(non_cancel), len(positive),
           "Separated negative-quantity returns and zero-quantity lines from sales.")

    before = len(positive)
    positive = positive.loc[positive["unit_price"] > 0].copy()
    record("positive_unit_price", before, len(positive), "Removed non-positive unit prices from positive sales lines.")

    before = len(positive)
    positive = positive.loc[positive["quantity"].notna() & positive["unit_price"].notna()].copy()
    record("numeric_completeness", before, len(positive), "Removed rows with missing/non-numeric quantity or unit price.")

    positive["revenue_gbp"] = positive["quantity"] * positive["unit_price"]
    positive["invoice_month"] = positive["invoice_date"].dt.to_period("M").astype(str)
    positive["customer_key"] = positive["customer_id"].map(lambda x: pseudonymise_customer(x, salt))
    positive["invoice"] = positive["invoice"].astype(str)
    positive["stock_code"] = positive["stock_code"].astype(str)
    positive["country"] = positive["country"].fillna("Unknown")
    positive["description"] = positive["description"].fillna("Unknown product")
    positive = positive.drop(columns=["customer_id", "is_cancellation"], errors="ignore")

    for frame in (returns, cancellations):
        if "customer_id" in frame:
            frame["customer_key"] = frame["customer_id"].map(lambda x: pseudonymise_customer(x, salt))
            frame.drop(columns=["customer_id"], inplace=True)
    log_df = pd.DataFrame(log)
    log_df.attrs["invalid_key_rows"] = int(len(invalid_key))
    log_df.attrs["zero_quantity_rows"] = int(len(zero_qty))
    return positive.reset_index(drop=True), log_df, returns.reset_index(drop=True), cancellations.reset_index(drop=True)
