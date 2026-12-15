import json
import re
import pandas as pd

REQUIRED_COLUMNS = ["txn_date", "narration", "debit", "credit", "balance"]
ALLOWED_CATEGORIES = {"Food", "Rent", "Shopping", "Salary", "Transfer", "EMI", "Other"}

def validate_transactions(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        raise ValueError("The uploaded CSV is empty.")
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))
    clean = df.copy()
    clean["txn_date"] = pd.to_datetime(clean["txn_date"], errors="coerce")
    if clean["txn_date"].isna().any():
        raise ValueError("One or more txn_date values are invalid. Use a recognizable date format.")
    clean["narration"] = clean["narration"].fillna("").astype(str).str.strip()
    if (clean["narration"] == "").any():
        raise ValueError("Narration cannot be blank.")
    for col in ["debit", "credit", "balance"]:
        clean[col] = pd.to_numeric(clean[col], errors="coerce")
    if clean[["debit", "credit"]].isna().all(axis=1).any():
        raise ValueError("Each row must contain either a debit amount or a credit amount.")
    if (clean["debit"].notna() & clean["credit"].notna()).any():
        raise ValueError("A row cannot contain both debit and credit amounts.")
    if clean["balance"].isna().any():
        raise ValueError("Balance values must be present and numeric.")
    if (clean[["debit", "credit"]] < 0).any().any():
        raise ValueError("Debit and credit amounts must not be negative.")
    return clean.reset_index(drop=True)

def mask_sensitive_text(text: str) -> str:
    """Mask long digit sequences and common password/token-like values before sending narration."""
    text = re.sub(r"(?<!\d)\d{6,}(?!\d)", "[REDACTED_NUMBER]", text)
    text = re.sub(r"(?i)(password|passwd|pwd|pin|otp)\s*[:=/-]?\s*\S+", r"\1 [REDACTED]", text)
    text = re.sub(r"(?i)(token|secret|api[_ -]?key)\s*[:=/-]?\s*\S+", r"\1 [REDACTED]", text)
    return text

def parse_ai_json(content: str):
    try:
        payload = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"AI returned invalid JSON: {exc}") from exc
    if isinstance(payload, dict):
        rows = payload.get("transactions")
    else:
        rows = payload
    if not isinstance(rows, list):
        raise ValueError("AI JSON must contain a 'transactions' array.")
    parsed = []
    for item in rows:
        if not isinstance(item, dict):
            raise ValueError("Each AI result must be a JSON object.")
        if not {"txn_index", "category", "confidence"}.issubset(item):
            raise ValueError("AI result is missing txn_index, category, or confidence.")
        category = str(item["category"])
        if category not in ALLOWED_CATEGORIES:
            category = "Other"
        try:
            confidence = float(item["confidence"])
        except (TypeError, ValueError):
            confidence = 0.0
        confidence = min(1.0, max(0.0, confidence))
        parsed.append({
            "txn_index": int(item["txn_index"]),
            "category": category,
            "confidence": confidence
        })
    return parsed

def apply_ai_results(df: pd.DataFrame, ai_results, threshold: float) -> pd.DataFrame:
    result = df.copy().reset_index(drop=True)
    result.insert(0, "txn_id", [f"TXN-{i+1:04d}" for i in range(len(result))])
    mapped = {}
    for item in ai_results:
        idx = item["txn_index"]
        if idx in mapped:
            continue
        mapped[idx] = item
    categories, confidences = [], []
    for idx in range(len(result)):
        item = mapped.get(idx)
        categories.append(item["category"] if item else "Other")
        confidences.append(item["confidence"] if item else 0.0)
    result["category"] = categories
    result["confidence"] = confidences
    result["status"] = result["confidence"].apply(
        lambda score: "Needs review" if score < threshold else "Categorized"
    )
    return result

def calculate_monthly_summary(df: pd.DataFrame) -> pd.DataFrame:
    eligible = df[df["status"] == "Categorized"].copy()
    if eligible.empty:
        return pd.DataFrame(columns=["month", "income", "spending", "savings"])
    eligible["month"] = pd.to_datetime(eligible["txn_date"]).dt.to_period("M").astype(str)
    eligible["income_value"] = eligible["credit"].fillna(0)
    eligible["spending_value"] = eligible["debit"].fillna(0)
    summary = eligible.groupby("month", as_index=False).agg(
        income=("income_value", "sum"),
        spending=("spending_value", "sum")
    )
    summary["savings"] = summary["income"] - summary["spending"]
    return summary
