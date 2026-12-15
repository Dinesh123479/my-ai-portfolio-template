# AI-19 Eight-Point Checklist

1. Objective: classify bank narrations and produce monthly spending summaries.
2. Dataset: 120 synthetic rows using the five required CSV columns.
3. Functional requirements: Streamlit upload/preview, validation, batch Groq classification, JSON parsing, monthly insight, chart, CSV download.
4. AI rule: configurable confidence threshold; low-confidence rows become `Needs review` and are excluded from automatic totals.
5. Technical constraints: Streamlit `app.py`, Groq API only for LLM calls, Pandas calculations, environment-based secret, minimum prompt data, UI error handling.
6. Testing and Responsible AI: 10 automated tests, test log, prompt improvement/re-test note, synthetic-only data, masking, hallucination log.
7. Submission: GitHub-ready files, prompts, sample CSV, `.env.example`, README and Streamlit Community Cloud deployment instructions.
8. Evaluation: batch JSON validity, confidence handling, and Pandas monthly totals are explicitly tested.
