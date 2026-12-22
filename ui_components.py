"""Midnight theme and dashboard cards."""
import re
from html import escape

import streamlit as st

RED, AMBER, GREEN, BLUE = "#EF4444", "#F59E0B", "#10B981", "#60A5FA"

CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
#MainMenu, footer, .stDeployButton {visibility:hidden}
header[data-testid="stHeader"]{background:transparent}
.stApp{background:var(--bg);color:var(--text);font-family:Inter,system-ui,sans-serif}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label,[data-testid="stMetricValue"]{color:var(--text)}
section[data-testid="stSidebar"]{background:var(--side);border-right:1px solid var(--line)}
.block-container{max-width:100%;padding:2.2rem 2.5rem 1rem}
.hero{background:linear-gradient(110deg,#312E81,#1D4ED8 55%,#0F766E);border-radius:12px;padding:1.2rem 1.6rem;margin-bottom:.6rem}
.hero h1{margin:0;padding:0;font-size:2rem;font-weight:800}.hero p{margin:.1rem 0 .5rem}
.pill{display:inline-block;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.3);border-radius:99px;padding:.2rem .75rem;margin:.2rem .4rem 0 0;font-size:.8rem;font-weight:600}
.card{background:color-mix(in srgb,var(--c,#60A5FA) 10%,var(--card));border:1px solid var(--line);border-left:5px solid var(--c,#60A5FA);border-radius:12px;padding:1rem 1.2rem;margin-bottom:.8rem;box-shadow:0 8px 22px rgba(0,0,0,.35);line-height:1.65}
.tall{min-height:200px}.card small{display:block;color:var(--muted)}
.big{font-size:3rem;font-weight:800;color:var(--c)}.mid{font-size:1.25rem;font-weight:800;color:var(--c)}
.bar{height:9px;background:var(--line);border-radius:9px;overflow:hidden}.bar div{height:100%;background:var(--c)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.8rem}
.stApp textarea{background:var(--card)!important;color:var(--text)!important;caret-color:var(--text)}
.stApp textarea::placeholder{color:var(--muted)}
[data-testid^="stBaseButton-secondary"],[data-testid="stBaseLinkButton-secondary"]{background:var(--card);border:1px solid var(--line);color:var(--text)}
[data-testid="stBaseButton-primary"],[data-testid="stBaseLinkButton-primary"]{background:#2563EB;border:0;color:#fff}
[data-testid="stCode"] pre{background:var(--card)!important}[data-testid="stCode"] code{color:var(--text)}
.hero{color:#fff}.hero p,.stApp .hero h1{color:#fff}
.card{color:var(--text);transition:transform .15s}.card:hover{transform:translateY(-3px)}
[data-testid="stMetricLabel"] p,[data-testid="stCaptionContainer"] p{color:var(--muted)}
[data-baseweb="input"],[data-baseweb="base-input"],.stApp input{background:var(--card)!important;color:var(--text)!important}
[class*="st-key-preset"] button{color:#fff!important;border:0!important;transition:transform .15s}
[class*="st-key-preset"] button p{color:#fff}[class*="st-key-preset"] button:hover{transform:scale(1.03)}
.st-key-preset0 button{background:linear-gradient(90deg,#DB2777,#F97316)!important}
.st-key-preset1 button{background:linear-gradient(90deg,#7C3AED,#2563EB)!important}
.st-key-preset2 button{background:linear-gradient(90deg,#B45309,#DC2626)!important}
.st-key-preset3 button{background:linear-gradient(90deg,#047857,#0891B2)!important}
[data-testid="stBaseButton-primary"]{background:linear-gradient(90deg,#7C3AED,#DB2777,#F97316)}
[data-testid="stBaseButton-primary"] p{color:#fff}
mark{padding:.1rem .35rem;border-radius:6px;color:#111;font-weight:600}
.brand{font-size:1.4rem;font-weight:800;background:linear-gradient(90deg,#7C3AED,#DB2777,#F97316);-webkit-background-clip:text;color:transparent}
section[data-testid="stSidebar"] [role="radiogroup"] label{width:100%;padding:.55rem .8rem;border-radius:10px;border:1px solid var(--line);background:var(--card);margin-bottom:.3rem;transition:transform .15s}
section[data-testid="stSidebar"] [role="radiogroup"] label:hover{transform:translateX(4px);border-color:#DB2777}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:linear-gradient(90deg,#7C3AED,#DB2777)}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p{color:#fff}
.kpis{display:grid;grid-template-columns:1fr 1fr;gap:.5rem}.kpis .card{margin:0;padding:.6rem .8rem}
[data-baseweb="select"]>div{background:var(--card)!important;color:var(--text)!important}
</style>"""


def html(content):
    st.markdown(content, unsafe_allow_html=True)


def safe(text):
    return escape(str(text)).replace("$", "&#36;").replace("\n", "<br>")


def tone(score):
    return RED if score < 40 else AMBER if score < 80 else GREEN


def card(body, color=BLUE, extra=""):
    html(f'<div class="card {extra}" style="--c:{color}">{body}</div>')


THEMES = {
    "dark": "--bg:#0B1120;--side:#111827;--card:#131C2E;--line:#263248;--text:#F3F4F6;--muted:#9CA3AF",
    "light": "--bg:linear-gradient(135deg,#FDF2F8,#EEF2FF 50%,#ECFEFF);--side:#F5F3FF;--card:#FFFFFF;"
             "--line:#DDD6FE;--text:#1E1B4B;--muted:#5B5B7A",
}


def render_header(theme):
    html(f"<style>:root{{{THEMES[theme]}}}</style>")
    badges = ["⚡ Groq Real-Time AI", "☁️ AWS PartyRock Cross-Check", "🧮 Neuro-Symbolic Math Guard"]
    html(CSS + '<div class="hero"><h1>🛡️ ShopTruth AI</h1>'
         "<p>Enterprise E-Commerce Hallucination and Consumer Fraud Auditor</p>"
         + "".join(f'<span class="pill">{b}</span>' for b in badges) + "</div>")


def render_score(r):
    s = r["trust_score"]
    card(f'<small>Consumer trust score</small><span class="big">{s}/100</span>'
         f'<div class="bar"><div style="width:{s}%"></div></div><p>{safe(r["verdict"])}</p>', tone(s), "tall")


def render_risk(r):
    card(f'<small>Risk level</small><span class="mid">{r["risk_level"]}</span>'
         f'<small>Flaw type</small>{safe(r["flaw_type"])}'
         f'<small>Engine used for this audit</small>{safe(r["engine"])}', tone(r["trust_score"]), "tall")


def render_partyrock():
    card('<small>Second opinion</small><span class="mid">AWS PartyRock</span><p>Copy the original '
         "listing below, then paste it into the Amazon Bedrock app for a manual cross-check.</p>",
         BLUE, "tall")


def render_evidence(r, triggers):
    color = tone(r["trust_score"])
    quote = f'<p class="mid">“{safe(r["evidence_span"])}”</p>' if r["evidence_span"] else ""
    pills = "".join(f'<span class="pill">{safe(k)}: {safe(", ".join(v))}</span>' for k, v in triggers.items())
    card(f'<small>Evidence and analysis</small>{quote}<p>{safe(r["hallucination_analysis"])}</p>'
         f'<small>Buyer protection advice</small><p>{safe(r["consumer_advice"])}</p>{pills}', color)


def render_math(d):
    if not d:
        return
    money = lambda v: "n/a" if v is None else f"₹{v:,.0f}"
    color = RED if d["ok"] is False else GREEN if d["ok"] else BLUE
    cells = [("MRP", money(d["mrp"])), ("Listed price", money(d["price"])),
             ("Expected at claimed %", money(d["expected_price"])),
             ("Actual discount", "n/a" if d["actual_pct"] is None else f'{d["actual_pct"]:.1f}%')]
    html('<div class="grid">' + "".join(
        f'<div class="card" style="--c:{color}"><small>{k}</small><span class="mid">{v}</span></div>'
        for k, v in cells) + "</div>")


def render_listing(title, text, color):
    card(f"<b>{title}</b><p>{safe(text)}</p>", color)
    st.code(text, language=None, wrap_lines=True)


def render_highlights(text, triggers):
    colors = ["#FDE047", "#F9A8D4", "#93C5FD", "#86EFAC"]
    lookup = {w: (colors[i % 4], name) for i, (name, words) in enumerate(triggers.items()) for w in words}
    if not lookup:
        card("No trigger words found in this listing.", GREEN)
        return
    pattern = "|".join(re.escape(w) for w in sorted(lookup, key=len, reverse=True))
    parts = re.split(f"(?<!\\w)({pattern})(?!\\w)", text, flags=re.I)
    body = "".join(
        f'<mark style="background:{lookup[p.lower()][0]}">{safe(p)}</mark>' if p.lower() in lookup else safe(p)
        for p in parts)
    legend = " ".join(f'<mark style="background:{colors[i % 4]}">{safe(n)}</mark>' for i, n in enumerate(triggers))
    card(f"{body}<p>{legend}</p>", "#A855F7")


def render_calculator():
    a, b = st.columns(2)
    mrp = a.number_input("MRP (₹)", min_value=1, value=25000, step=500)
    percent = b.slider("Claimed discount %", 0, 95, 60)
    price = mrp * (1 - percent / 100)
    card(f'<small>Fair price at {percent}% off</small><span class="big">₹{price:,.0f}</span>'
         f"<small>You save ₹{mrp - price:,.0f}</small>", "#06B6D4")


def render_checklist():
    items = ["Price matches the claimed discount", "Seller ratings checked", "Warranty terms are in writing",
             "Certification verified with the issuer", "Return policy read"]
    done = sum(st.checkbox(item, key=f"check{i}") for i, item in enumerate(items))
    st.progress(done / len(items), text=f"{done} of {len(items)} checks done")


def render_chart(history):
    if not history:
        st.caption("Run an audit to see your session scores.")
    for number, item in enumerate(reversed(history), 1):
        score = item["result"]["trust_score"]
        card(f'<small>Audit {number}: {safe(item["input"][:60])}</small><b>{score}/100</b>'
             f'<div class="bar"><div style="width:{score}%"></div></div>', tone(score))


def render_kpis(history):
    scores = [a["result"]["trust_score"] for a in history]
    blocked = sum(a["result"]["verdict"].startswith("MISLEADING") for a in history)
    tiles = [("Audited", len(scores), BLUE), ("Flagged", blocked, RED),
             ("Passed", len(scores) - blocked, GREEN),
             ("Avg score", f"{sum(scores) / len(scores):.0f}" if scores else "0", AMBER)]
    html('<div class="kpis">' + "".join(
        f'<div class="card" style="--c:{c}"><small>{k}</small><span class="mid">{v}</span></div>'
        for k, v, c in tiles) + "</div>")