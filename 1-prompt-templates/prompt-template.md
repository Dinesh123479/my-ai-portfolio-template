# Prompt 01: <short title>

**Task:**  I wanted the AI to analyze bank transactions and categorize each transaction into categories such as Food, Shopping, Travel, Bills, and Entertainment.

## Weak prompt (before)
```
Categorize this bank transaction.
```

## Improved prompt (after)
```
ROLE:I am an intelligent bank transaction analysis assistant.
TASK:Analyze the given bank transaction and assign it
to the most suitable spending category.
CONTEXT:The transaction may contain a description, amount,
date, and other details.
INSTRUCTIONS / CONSTRAINTS:
- Identify the purpose of the transaction.
- Use categories such as Food, Shopping, Travel,
  Bills, Entertainment, and Other.
- Do not invent missing transaction details.
- If the transaction is unclear, mark it for review.
- Avoid making unsupported assumptions.
FORMAT / AUDIENCE / TONE:
Return the result in a structured format containing:
1. Transaction description
2. Assigned category
3. Reason for categorization
4. Confidence level
5. Review status
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before |2 | 1 | 3 | 2 |
| ChatGPT | after | 5 | 5 | 5 | 4|
| Gemini | before | 2 | 2 | 3  |2 |
| Gemini | after | 5 | 5 | 4 | 4 |
| Claude | before | 2 | 2 | 3 | 2 |
| Claude | after | 5 | 5 |  5| 4 |
| Copilot | before | 2 | 2 | 3 | 2 |
| Copilot | after | 5 | 5 | 4 |  4|

## Failure observed
The original prompt was too short and did not provide clear instructions. The AI could produce inconsistent categories and might make assumptions when transaction descriptions were unclear.

## Change made
Added a specific role, task, context, constraints, and structured output format. Also instructed the AI to flag unclear transactions for manual review.

## Result after change
Improved / No change / Worse
Improved (to be confirmed through actual testing).

## Honest conclusion
A well-structured prompt helps improve the relevance, consistency, and organization of AI-generated results. However, prompt engineering cannot guarantee 100% accuracy. Human verification is still important for unclear transactions.
