import json
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from pypdf import PdfReader

load_dotenv()
st.set_page_config(page_title="AI Invoice Extractor", page_icon="🧾")
st.title("🧾 AI Invoice Extractor")
st.write("Upload a TXT or text-based PDF invoice to extract its details.")

def read_invoice(file):
    ext = Path(file.name).suffix.lower()
    if ext == ".txt":
        return file.getvalue().decode("utf-8", errors="ignore")
    if ext == ".pdf":
        reader = PdfReader(file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    raise ValueError("Upload a .txt or .pdf file.")

def analyze_invoice(invoice_text):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")
    client = Groq(api_key=api_key)
    prompt = f"""Extract invoice details. Do not guess missing information.
Return valid JSON with keys: customer_name, company_name, invoice_number,
invoice_date, billing_amount, currency, payment_method, payment_status.
Use "Not provided" for missing values.
Invoice text:
{invoice_text}"""
    result = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
        messages=[
            {"role": "system", "content": "You accurately extract invoice fields and never invent details."},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
        response_format={"type": "json_object"},
    )
    return json.loads(result.choices[0].message.content)

uploaded = st.file_uploader("Choose invoice", type=["txt", "pdf"])
if uploaded:
    try:
        text = read_invoice(uploaded)
        with st.expander("View invoice text"):
            st.text(text)
        if st.button("Extract details", type="primary"):
            with st.spinner("Analyzing with Groq AI..."):
                details = analyze_invoice(text)
            st.success("Extraction complete!")
            st.json(details)
            st.dataframe(
                [{"Field": k.replace("_", " ").title(), "Value": v} for k, v in details.items()],
                use_container_width=True,
                hide_index=True,
            )
    except Exception as error:
        st.error(f"Unable to process invoice: {error}")

st.caption("The included invoices are fictional examples for testing.")
