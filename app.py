"""Run with: streamlit run app.py"""
import csv
import io
from collections import Counter
from datetime import datetime, timezone

import streamlit as st

st.set_page_config(page_title="ShopTruth AI", page_icon="🛡️", layout="wide")

import ai_auditor
import aws_service
import config
import ui_components as ui

AUDIT, ANALYTICS, TOOLS, HISTORY = "🔍 Audit workspace", "📊 Analytics", "🧰 Buyer tools", "🗂️ Audit history"

state = st.session_state
for key, default in {"listing_input": "", "latest": None, "history": [], "notice": False,
                     "theme": "light", "celebrate": False, "page": AUDIT}.items():
    state.setdefault(key, default)
# Keep widget values when the user moves between pages.
for key in ["listing_input"] + [f"check{i}" for i in range(5)]:
    if key in state:
        state[key] = state[key]


def fill(text):
    state.listing_input, state.latest, state.notice = text, None, False


def clear_result():
    state.latest, state.notice = None, False


def show(audit):
    state.listing_input, state.latest, state.page = audit["input"], audit, AUDIT


def toggle_theme():
    state.theme = "dark" if state.theme == "light" else "light"


def clear_history():
    state.history, state.latest = [], None


def run_audit():
    text = state.listing_input.strip()
    state.notice = not text
    if not text:
        return
    with st.spinner("Auditing listing..."):
        audit = {"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"), "input": text,
                 "result": ai_auditor.audit_listing(text),
                 "math": ai_auditor.check_discount_math(text),
                 "triggers": aws_service.analyze_triggers(text)}
    state.latest = audit
    state.history.insert(0, audit)
    state.celebrate = audit["result"]["trust_score"] >= 80


def history_csv(items):
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(["time_utc", "score", "verdict", "flaw", "listing"])
    for a in items:
        r, text = a["result"], a["input"]
        if text.startswith(("=", "+", "-", "@")):  # block spreadsheet formula injection
            text = "'" + text
        writer.writerow([a["timestamp"], r["trust_score"], r["verdict"], r["flaw_type"], text])
    return out.getvalue().encode("utf-8-sig")


st.button("🌙" if state.theme == "light" else "☀️", key="theme_button", on_click=toggle_theme,
          help="Switch between light and dark")
ui.render_header(state.theme)

with st.sidebar:
    ui.html('<div class="brand">🛡️ ShopTruth AI</div>')
    st.radio("Navigation", [AUDIT, ANALYTICS, TOOLS, HISTORY], key="page", label_visibility="collapsed")
    ui.render_kpis(state.history)
    st.divider()
    online = config.GROQ_API_KEY and not (state.history and state.history[0]["result"]["fallback"])
    ui.card("🟢 AI engine ready" if online else "🟠 Offline verifier", ui.GREEN if online else ui.AMBER)
    with st.expander("System stack"):
        for label, value in config.STACK:
            st.caption(f"{label}: {value}")
    st.link_button("☁️ Open AWS PartyRock", config.AWS_PARTYROCK_URL, use_container_width=True)

if state.page == AUDIT:
    for i, (column, (name, text)) in enumerate(zip(st.columns(4), config.PRESETS.items())):
        column.button(name, key=f"preset{i}", on_click=fill, args=(text,), use_container_width=True)
    st.text_area("Product listing", key="listing_input", height=140, max_chars=4500, on_change=clear_result,
                 placeholder="Paste a product description")
    run_column, clear_column = st.columns([4, 1])
    run_column.button("🔍 Run Deep Audit", type="primary", on_click=run_audit, use_container_width=True)
    clear_column.button("🗑️ Clear", on_click=fill, args=("",), use_container_width=True)
    if state.notice:
        st.info("Paste a listing or pick a preset first.")

    audit = state.latest
    if audit:
        result = audit["result"]
        flagged = result["verdict"] == ai_auditor.FLAGGED
        if state.celebrate:
            st.balloons()
            state.celebrate = False
        one, two, three = st.columns(3)
        with one:
            ui.render_score(result)
        with two:
            ui.render_risk(result)
        with three:
            ui.render_partyrock()
            st.link_button("☁️ Cross-Verify on AWS PartyRock", config.AWS_PARTYROCK_URL,
                           type="primary", use_container_width=True)
        evidence, compare, claims = st.tabs(["🚨 Evidence", "⚖️ Before and after", "🎨 Claim highlighter"])
        with evidence:
            ui.render_evidence(result, audit["triggers"])
            ui.render_math(audit["math"])
        with compare:
            before, after = st.columns(2)
            with before:
                ui.render_listing("❌ Original Misleading Listing" if flagged else "Original Listing",
                                  audit["input"], ui.RED if flagged else ui.BLUE)
            with after:
                ui.render_listing("✅ ShopTruth Auto-Fixed Honest Listing", result["auto_fixed_text"], ui.GREEN)
        with claims:
            ui.render_highlights(audit["input"], audit["triggers"])
        a, b = st.columns(2)
        a.download_button("📥 Audit certificate (.TXT)", aws_service.build_certificate(audit),
                          "shoptruth_certificate.txt", "text/plain", use_container_width=True)
        b.download_button("📥 JSON log", aws_service.build_json(audit),
                          "shoptruth_log.json", "application/json", use_container_width=True)

elif state.page == ANALYTICS:
    if not state.history:
        st.info("No audits yet.")
    else:
        flaws = Counter(f for a in state.history for f in a["result"]["flaw_type"].split(", ") if f != "None")
        left, right = st.columns(2)
        with left:
            st.subheader("Trust scores")
            ui.render_chart(state.history)
        with right:
            st.subheader("Flaws detected")
            for flaw, count in flaws.most_common():
                ui.card(f"<b>{ui.safe(flaw)}</b><br>{count} listing(s)", ui.RED)
            if not flaws:
                ui.card("No flaws detected", ui.GREEN)

elif state.page == TOOLS:
    calculator, checklist = st.tabs(["🧮 Discount calculator", "✅ Buyer checklist"])
    with calculator:
        ui.render_calculator()
    with checklist:
        ui.render_checklist()

else:
    search_column, filter_column = st.columns([3, 1])
    query = search_column.text_input("Search listings").lower()
    verdict = filter_column.selectbox("Verdict", ["All", ai_auditor.FLAGGED, ai_auditor.SAFE])
    rows = [a for a in state.history
            if query in a["input"].lower() and verdict in ("All", a["result"]["verdict"])]
    if not rows:
        st.info("No matching audits.")
    for i, item in enumerate(rows):
        score = item["result"]["trust_score"]
        body, action = st.columns([5, 1])
        with body:
            ui.card(f'<b>{score}/100</b> · {ui.safe(item["result"]["flaw_type"])}'
                    f'<small>{ui.safe(item["input"][:110])}</small>', ui.tone(score))
        action.button("Open", key=f"open{i}", on_click=show, args=(item,), use_container_width=True)
    if state.history:
        a, b = st.columns(2)
        a.download_button("📥 Export CSV", history_csv(rows), "shoptruth_history.csv", "text/csv",
                          use_container_width=True)
        b.button("Clear history", on_click=clear_history, use_container_width=True)