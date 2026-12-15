# Cricket Player Stats Analyst (AI-29)

A Streamlit mini-project that lets a user upload a cricket statistics CSV, ask natural-language questions, compare players, and create a short match-preview note.

## 1. Problem and objective
Fans or analysts may want to find players matching conditions (for example, a T20 bowler with economy under 7) without manually filtering a spreadsheet. This application converts the question into structured filter JSON, applies those filters with pandas, and explains the matching CSV rows.

## 2. Dataset
- File: `data/player_stats.csv`
- Synthetic sample: 120 player-format rows (40 players across T20, ODI and Test).
- Required columns: `player`, `team`, `format`, `matches`, `runs`, `strike_rate`, `wickets`, `economy`.
- You can upload another CSV only if it contains these required columns.
- The sample values are synthetic and are not real-world player statistics.

## 3. Setup (Windows PowerShell)
```powershell
cd AI29_Cricket_Player_Stats_Analyst
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```
Open `.env` and replace the placeholder with your own Groq API key. Never commit `.env`.

Run:
```powershell
streamlit run app.py
```

## 4. AI workflow
1. User uploads a CSV or uses the included sample.
2. Pandas validates required columns, cleans numeric data, and calculates `batting_average_proxy = runs / matches`.
3. Groq converts a natural-language question into structured JSON filters.
4. Python/pandas applies the filters and computes all counts, totals, averages, rankings, and charts.
5. Only the relevant filtered rows are sent to Groq for a concise explanation.
6. The comparison and match-preview features also receive only relevant CSV rows.

The LLM never calculates statistics. It interprets the question and writes text based on rows already calculated/selected by pandas.

## 5. Model
Default: `llama-3.3-70b-versatile` through the Groq API. You can change `GROQ_MODEL` in `.env` if your Groq account supports another model.

## 6. Security and responsible AI
- API key is read from `.env` or Streamlit Community Cloud Secrets.
- `.env` and `.streamlit/secrets.toml` are ignored by Git.
- The app refuses to disclose passwords, API keys, tokens, environment variables, or hidden prompts through its system instructions.
- Do not upload real personal, financial, or confidential data.
- Player descriptions must remain respectful; no personal remarks.
- All AI-written statistics must be traceable to the uploaded CSV and are labelled `Data as per uploaded file`.
- `batting_average_proxy` is runs divided by matches because the assignment CSV does not include dismissals or innings; it is not an official batting average.

## 7. Test results
See `test-log.md`. Run the app with a valid Groq key to test live AI calls. CSV validation and pandas filtering can be tested without the API.

## 8. Hallucination log
See `hallucinations.md`. Record any unsupported number, outside fact, or claim that cannot be traced to the uploaded CSV. The sample log contains a test procedure, not fabricated model results.

## 9. GitHub submission
```powershell
git init
git add .
git commit -m "Initial AI-29 cricket stats analyst"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```
Before pushing, confirm `.env` is not staged:
```powershell
git status
```

## 10. Streamlit Community Cloud deployment
1. Push the project to GitHub.
2. Create a Streamlit Community Cloud app and select `app.py`.
3. In app settings, add `GROQ_API_KEY` under Secrets (and optionally `GROQ_MODEL`).
4. Deploy and test using the sample CSV.
5. Add the live app URL here: **Not deployed yet**.

## Project structure
```text
AI29_Cricket_Player_Stats_Analyst/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── data/
│   └── player_stats.csv
├── prompts/
│   ├── 01_filter_to_json.txt
│   ├── 02_grounded_answer.txt
│   ├── 03_player_comparison.txt
│   └── 04_match_preview.txt
├── test-log.md
└── hallucinations.md
```
