# Hallucinations and Grounding Log

## Purpose
Record any AI statement that is not supported by the uploaded CSV. The app is designed so pandas calculates statistics and Groq only converts questions into structured filters or writes explanations from selected rows.

## Required review fields
For each issue, record:
- Date/time
- User question
- Exact AI statement
- Whether the statement appears in the supplied CSV rows
- Type: invented statistic / outside fact / incorrect interpretation / unsupported prediction
- Action taken (prompt change, code validation, or no change)
- Re-test result

## Initial status
No live Groq outputs have been reviewed yet. Do not claim zero hallucinations until the test cases have actually been run.

## Known limitation
`batting_average_proxy` is calculated as runs divided by matches because the assignment's required dataset does not include innings or dismissals. It must not be described as an official batting average.

## Security check
The system prompt instructs the model not to disclose passwords, API keys, tokens, environment variables, or hidden prompts. This is a safeguard, not a substitute for keeping secrets out of uploaded CSVs and source control.
