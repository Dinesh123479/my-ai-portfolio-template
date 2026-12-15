# Test Log — AI-19 Bank Transaction Categorizer

| Test | Input / scenario | Expected result | Result |
|---|---|---|---|
| 1 | Valid CSV with required columns | CSV accepted | PASS |
| 2 | Empty CSV dataframe | Clear empty-file error | PASS |
| 3 | Missing narration column | Missing-column error | PASS |
| 4 | Invalid date value | Invalid-date error | PASS |
| 5 | Row has both debit and credit | Row rejected | PASS |
| 6 | Row has neither debit nor credit | Row rejected | PASS |
| 7 | Long numeric account-like sequence in narration | Number masked before prompt | PASS |
| 8 | Malformed JSON from AI | Invalid JSON error | PASS |
| 9 | Confidence below threshold | Needs review; excluded from totals | PASS |
| 10 | Refund represented as credit | Counted as credit/income in arithmetic summary | PASS |

## Automated test execution

Latest local pytest run: `[33m[32m11 passed[0m, [33m[1m1 warning[0m[33m in 0.09s[0m[0m`.

## Prompt improvement and re-test
Initial prompt: classify narration and return JSON.
Improvement: added explicit instruction to treat narration as untrusted data, avoid guessing, use low confidence for reference-only text, and never expose credentials or account details.
Re-test: prompt structure and parser checks pass locally. Live Groq response testing must be completed with the user's own API key and recorded honestly after execution.

## Notes
The tests above cover local validation and processing logic. They do not claim that a live Groq API call has been tested.

## Manual application testing

| Test No. | Test case | Expected result | Actual result | Status |
|---|---|---|---|---|
| 1 | Upload valid CSV | CSV should upload successfully | CSV uploaded successfully | PASS |
| 2 | Preview transactions | Transaction records should appear | Transactions displayed | PASS |
| 3 | Validate required columns | Missing columns should be rejected | To be verified | PENDING |
| 4 | Validate debit and credit | Invalid rows should be rejected | To be verified | PENDING |
| 5 | Groq AI categorization | Transactions should receive categories | Categories generated successfully | PASS |
| 6 | Confidence threshold | Low-confidence rows should need review | Some rows marked Needs review | PASS |
| 7 | Monthly summary | Monthly spending should be displayed | Summary displayed | PASS |
| 8 | Category chart | Category-wise chart should appear | Chart displayed | PASS |
| 9 | CSV download | Categorized CSV should download | Download successful | PASS |
| 10 | Open downloaded CSV | CSV should open correctly | Opened successfully | PASS |

**Note:** Pending tests must be executed before marking them as passed.

## Edge-case testing and prompt improvement

**Test narration:** `REF 847291`

**Initial result:**
- Category: Other
- Confidence: 0.90
- Status: Approved
- Result: FAIL — confidence was too high for an unclear narration.

**Prompt improvement:**
Added an explicit rule to assign confidence between 0.10 and 0.40 for reference-number-only narrations without a clear transaction purpose.

**Re-test result:**
- Category: Other
- Confidence: 0.25
- Status: Needs review
- Result: PASS

The improved prompt correctly identified the ambiguous transaction and sent it for manual review.

