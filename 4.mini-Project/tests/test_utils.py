import json
import pandas as pd
import pytest
from utils import (
    validate_transactions, mask_sensitive_text, parse_ai_json,
    apply_ai_results, calculate_monthly_summary
)

def sample_df():
    return pd.DataFrame({
        "txn_date": ["2026-01-01", "2026-01-02", "2026-02-01"],
        "narration": ["UPI/FOOD/123", "SALARY/JAN", "REFUND/SHOP"],
        "debit": [250, None, None],
        "credit": [None, 30000, 500],
        "balance": [9750, 39750, 40250]
    })

def test_valid_csv():
    assert len(validate_transactions(sample_df())) == 3

def test_empty_csv_rejected():
    with pytest.raises(ValueError, match="empty"):
        validate_transactions(pd.DataFrame())

def test_missing_column_rejected():
    with pytest.raises(ValueError, match="Missing required"):
        validate_transactions(sample_df().drop(columns=["narration"]))

def test_invalid_date_rejected():
    df = sample_df()
    df.loc[0, "txn_date"] = "not-a-date"
    with pytest.raises(ValueError, match="txn_date"):
        validate_transactions(df)

def test_both_debit_and_credit_rejected():
    df = sample_df()
    df.loc[0, "credit"] = 10
    with pytest.raises(ValueError, match="both"):
        validate_transactions(df)

def test_neither_debit_nor_credit_rejected():
    df = sample_df()
    df.loc[0, ["debit", "credit"]] = None
    with pytest.raises(ValueError, match="either"):
        validate_transactions(df)

def test_sensitive_number_masked():
    assert "123456789012" not in mask_sensitive_text("UPI/123456789012")

def test_invalid_json_rejected():
    with pytest.raises(ValueError, match="invalid JSON"):
        parse_ai_json("not-json")

def test_low_confidence_excluded_from_totals():
    df = validate_transactions(sample_df())
    results = [
        {"txn_index": 0, "category": "Food", "confidence": 0.95},
        {"txn_index": 1, "category": "Salary", "confidence": 0.92},
        {"txn_index": 2, "category": "Shopping", "confidence": 0.30},
    ]
    categorized = apply_ai_results(df, results, 0.70)
    summary = calculate_monthly_summary(categorized)
    assert "2026-02" not in summary["month"].tolist()

def test_refund_credit_is_included_in_credit_arithmetic():
    df = validate_transactions(sample_df())
    results = [
        {"txn_index": 0, "category": "Food", "confidence": 0.9},
        {"txn_index": 1, "category": "Salary", "confidence": 0.9},
        {"txn_index": 2, "category": "Shopping", "confidence": 0.9},
    ]
    summary = calculate_monthly_summary(apply_ai_results(df, results, 0.7))
    feb = summary[summary["month"] == "2026-02"].iloc[0]
    assert feb["income"] == 500

def test_reference_number_only_can_be_low_confidence():
    parsed = parse_ai_json(json.dumps({"transactions": [
        {"txn_index": 0, "category": "Other", "confidence": 0.1}
    ]}))
    assert parsed[0]["category"] == "Other"
    assert parsed[0]["confidence"] < 0.7
