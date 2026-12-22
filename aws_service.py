"""Hype triggers, certificate export and the AWS PartyRock hand-off. No AWS keys."""
import json
import re

from config import AWS_PARTYROCK_URL

TRIGGERS = {
    "Price pressure": r"\b(?:discount|off|deal|offer|free|cheapest)\b",
    "Urgency": r"\b(?:today|hurry|limited|now|last chance)\b",
    "Borrowed authority": r"\b(?:certified|approved|endorsed|NASA|ISRO)\b",
    "Absolute promise": r"\b(?:unconditional|guaranteed?|instant|best|lifetime)\b|100%",
}


def analyze_triggers(text: str) -> dict:
    found = {name: sorted({m.lower() for m in re.findall(rx, text, re.I)}) for name, rx in TRIGGERS.items()}
    return {name: words for name, words in found.items() if words}


def build_json(audit: dict) -> str:
    return json.dumps({**audit, "cross_check_url": AWS_PARTYROCK_URL}, ensure_ascii=False, indent=2)


def build_certificate(audit: dict) -> str:
    r = audit["result"]
    return "\n".join([
        "SHOPTRUTH AI: AUDIT CERTIFICATE", f"Issued (UTC): {audit['timestamp']}",
        f"Verdict: {r['verdict']}", f"Trust score: {r['trust_score']}/100 ({r['risk_level']})",
        f"Flaw type: {r['flaw_type']}", f"Engine: {r['engine']}",
        "", "ORIGINAL LISTING", audit["input"],
        "", "EVIDENCE", r["evidence_span"] or "None",
        "", "ANALYSIS", r["hallucination_analysis"],
        "", "BUYER ADVICE", r["consumer_advice"],
        "", "AUTO-FIXED LISTING", r["auto_fixed_text"],
        "", f"Cross-check: {AWS_PARTYROCK_URL}",
        "Automated screening result. Not a legal or regulatory finding.",
    ])