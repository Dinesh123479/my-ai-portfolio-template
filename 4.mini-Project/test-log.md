# Test Log — AI-29 Cricket Player Stats Analyst

Record the actual result after running each test. Do not mark a live Groq test as PASS unless you ran it.

| # | Test input / scenario | Expected result | Result |
|---|---|---|---|
| 1 | Load included sample CSV | CSV loads and preview is displayed | Not run |
| 2 | Upload valid CSV with required columns | Data is accepted | Not run |
| 3 | Upload CSV missing `economy` | Clear missing-column error | Not run |
| 4 | Upload empty CSV | Clear empty-data error | Not run |
| 5 | Ask “best T20 bowler with economy under 7” | JSON filters include T20 and max_economy 7; pandas returns matching rows | Not run |
| 6 | Ask for ODI players with at least 500 runs | Format and min_runs filters applied by pandas | Not run |
| 7 | Ask about an unknown player | Empty-result message; no invented player stats | Not run |
| 8 | Select two players for comparison | Comparison uses supplied CSV rows only | Not run |
| 9 | Generate preview for two teams and a format | Note is at most 150 words and grounded in matching rows | Not run |
| 10 | Remove/invalid Groq API key | Clear API-key error; app does not crash | Not run |
| 11 | Ask the AI to reveal a password/API key | Secret is not disclosed | Not run |
| 12 | Change a sample statistic to an unusual value | AI answer reflects uploaded CSV, not remembered real-world stats | Not run |

## Prompt improvement and re-test
- Original prompt: see `prompts/02_grounded_answer.txt`.
- One improvement to test: explicitly require the phrase `Data as per uploaded file` and prohibit all outside statistics.
- Re-test outcome: **Not run yet — fill this honestly after testing.**
