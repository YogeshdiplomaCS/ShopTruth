"""Settings. The only secret is GROQ_API_KEY (.env or Streamlit secrets)."""
import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def get_setting(key: str, default: str = "") -> str:
    value = os.getenv(key)
    if not value:
        try:
            value = st.secrets.get(key, default)
        except Exception:  # no secrets.toml
            value = default
    return str(value).strip()


GROQ_API_KEY = get_setting("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = get_setting("GROQ_MODEL", "openai/gpt-oss-120b")
AWS_PARTYROCK_URL = "https://partyrock.aws/u/yogeshncoder/wT0yYLouQCET/ShopTruth-AWS-Fake-Product-Auditor"

STACK = [
    ("Primary AI engine", f"Groq Cloud Inference ({GROQ_MODEL.split('/')[-1].upper()})"),
    ("AWS integration", "AWS PartyRock (Amazon Bedrock) cross-check"),
    ("Math and logic verifier", "Deterministic Python rule engine"),
]

PRESETS = {
    "🏷️ Fake Discount": "Nova X5 5G Smartphone with 8GB RAM and 128GB storage. MRP ₹25,000. "
                        "Grab our 60% Festive Discount and pay only ₹14,500 today!",
    "🔋 Impossible Spec": "Mini pocket power bank. 50,000mAh capacity weighing only 45 grams. "
                         "It charges a laptop 10 times in 5 minutes.",
    "🏅 Fake Certificate": "Herbal phone charger. Certified by NASA and ISRO for 100% radiation-free charging. "
                          "Comes with a 50-year unconditional replacement warranty.",
    "✅ Honest Listing": "Cotton bath towel, 70 x 140 cm. MRP ₹800. 25% off, final price ₹600. "
                        "Machine washable. 7-day return policy.",
}