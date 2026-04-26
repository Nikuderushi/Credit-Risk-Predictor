# 1 = good (Lower Risk), 0 = Bad (higher Risk)

import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Credit Risk Predictor",
    page_icon="🏦",
    layout="centered",
)

# ── Premium CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;600&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root tokens ── */
:root {
    --navy:   #0a1628;
    --navy2:  #0f1f3d;
    --navy3:  #162848;
    --gold:   #c9a84c;
    --gold2:  #e8c97a;
    --cream:  #f5f0e8;
    --white:  #ffffff;
    --danger: #c0392b;
    --success:#1a6b45;
    --muted:  #8a9ab5;
    --border: rgba(201,168,76,0.25);
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--navy) !important;
    color: var(--cream) !important;
}

.stApp {
    background: linear-gradient(160deg, #0a1628 0%, #0f1f3d 50%, #0a1628 100%) !important;
    min-height: 100vh;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 1.5rem 4rem !important; max-width: 780px !important; }

/* ── Decorative top bar ── */
.top-bar {
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
    margin-bottom: 2.5rem;
}

/* ── Logo / Header ── */
.brand-header {
    text-align: center;
    margin-bottom: 2.5rem;
    padding-bottom: 2rem;
    border-bottom: 1px solid var(--border);
}

.brand-name {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.6rem;
    font-weight: 300;
    letter-spacing: 0.18em;
    color: var(--white);
    text-transform: uppercase;
}

.brand-name span {
    color: var(--gold);
}

.brand-tagline {
    font-size: 0.72rem;
    letter-spacing: 0.38em;
    color: var(--muted);
    text-transform: uppercase;
    margin-top: 0.35rem;
}

.brand-divider {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    margin-top: 1rem;
}

.brand-divider-line {
    height: 1px;
    width: 60px;
    background: var(--border);
}

.brand-divider-dot {
    width: 5px; height: 5px;
    background: var(--gold);
    transform: rotate(45deg);
}

/* ── Section label ── */
.section-label {
    font-size: 0.65rem;
    letter-spacing: 0.32em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 1.2rem;
    margin-top: 2rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* ── Card wrapper — target Streamlit's native group containers ── */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(135deg, rgba(15,31,61,0.9) 0%, rgba(22,40,72,0.9) 100%) !important;
    border: 1px solid var(--border) !important;
    border-radius: 2px !important;
    padding: 0.4rem 0.6rem !important;
    margin-bottom: 1.2rem !important;
    box-shadow: 0 8px 40px rgba(0,0,0,0.4), inset 0 1px 0 rgba(201,168,76,0.08) !important;
}

/* ── Input labels ── */
label, .stSelectbox label, .stNumberInput label {
    font-size: 0.7rem !important;
    letter-spacing: 0.22em !important;
    text-transform: uppercase !important;
    color: var(--muted) !important;
    font-weight: 400 !important;
    margin-bottom: 0.3rem !important;
}

/* ── Input fields ── */
input[type="number"],
.stTextInput input,
.stNumberInput input {
    background: rgba(10,22,40,0.7) !important;
    border: 1px solid rgba(201,168,76,0.2) !important;
    border-radius: 2px !important;
    color: var(--cream) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
    padding: 0.6rem 0.85rem !important;
    transition: border-color 0.2s ease !important;
}
input[type="number"]:focus,
.stTextInput input:focus,
.stNumberInput input:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 2px rgba(201,168,76,0.08) !important;
}

/* ── Select box ── */
.stSelectbox > div > div {
    background: rgba(10,22,40,0.7) !important;
    border: 1px solid rgba(201,168,76,0.2) !important;
    border-radius: 2px !important;
    color: var(--cream) !important;
}
.stSelectbox > div > div:hover,
.stSelectbox > div > div:focus-within {
    border-color: var(--gold) !important;
}
[data-baseweb="select"] span,
[data-baseweb="select"] div {
    color: var(--cream) !important;
    background: transparent !important;
}
[data-baseweb="popover"] ul li {
    background: var(--navy2) !important;
    color: var(--cream) !important;
}
[data-baseweb="popover"] ul li:hover {
    background: var(--navy3) !important;
    color: var(--gold) !important;
}

/* ── Number input spinner ── */
.stNumberInput button {
    background: rgba(201,168,76,0.08) !important;
    border-color: rgba(201,168,76,0.2) !important;
    color: var(--gold) !important;
}

/* ── CTA Button ── */
.stButton > button {
    width: 100% !important;
    background: linear-gradient(135deg, #b8972d 0%, #e8c97a 50%, #c9a84c 100%) !important;
    color: var(--navy) !important;
    border: none !important;
    border-radius: 2px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.75rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.28em !important;
    text-transform: uppercase !important;
    padding: 0.85rem 2rem !important;
    margin-top: 1.5rem !important;
    cursor: pointer !important;
    transition: all 0.25s ease !important;
    box-shadow: 0 4px 20px rgba(201,168,76,0.25) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 30px rgba(201,168,76,0.35) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Result badge ── */
.result-good {
    text-align: center;
    padding: 1rem 0 0.5rem;
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.5rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    color: #27ae60;
    text-transform: uppercase;
}
.result-bad {
    text-align: center;
    padding: 1rem 0 0.5rem;
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.5rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    color: #e74c3c;
    text-transform: uppercase;
}
.result-sub {
    text-align: center;
    font-size: 0.68rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 0.5rem;
}


</style>

<div class="top-bar"></div>

<div class="brand-header">
    <div class="brand-name">Credit <span>Risk</span> Predictor</div>
    <div class="brand-tagline">Risk Intelligence Platform</div>
    <div class="brand-divider">
        <div class="brand-divider-line"></div>
        <div class="brand-divider-dot"></div>
        <div class="brand-divider-line"></div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Load model & encoders ─────────────────────────────────────────────────────
@st.cache_resource
def load_artifacts():
    model = joblib.load("extra_trees_credit_model.pkl")
    encoder = {
        col: joblib.load(f"{col}_encoder.pkl")
        for col in ["Sex", "Housing", "Saving accounts", "Checking account"]
    }
    return model, encoder

model, encoder = load_artifacts()

# ── Form ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Personal Information</div>', unsafe_allow_html=True)
with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=18, max_value=80, value=30)
    with col2:
        sex = st.selectbox("Gender", ["male", "female"])
    job = st.number_input("Employment Level  (0 = Unskilled · 3 = Highly Skilled)", min_value=0, max_value=3, value=1)

st.markdown('<div class="section-label">Financial Profile</div>', unsafe_allow_html=True)
with st.container(border=True):
    col3, col4 = st.columns(2)
    with col3:
        housing = st.selectbox("Housing Status", ["own", "rent", "free"])
    with col4:
        saving_accounts = st.selectbox("Savings Account Size", ["little", "moderate", "rich", "quite rich"])

    col5, col6 = st.columns(2)
    with col5:
        checking_account = st.selectbox("Checking Account Size", ["little", "moderate", "rich"])
    with col6:
        credit_amount = st.number_input("Credit Amount (₹)", min_value=0, value=10000, step=500)

    duration = st.number_input("Loan Duration (months)", min_value=1, value=12)

# ── Gauge helper ──────────────────────────────────────────────────────────────
def build_gauge(score: float, label: str, is_good: bool):
    color = "#27ae60" if is_good else "#e74c3c"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={
            "suffix": "%",
            "font": {"size": 36, "color": "#f5f0e8", "family": "Cormorant Garamond, serif"}
        },
        gauge={
            "axis": {
                "range": [0, 100],
                "tickwidth": 1,
                "tickcolor": "#8a9ab5",
                "tickfont": {"color": "#8a9ab5", "size": 10},
                "nticks": 6,
            },
            "bar": {"color": color, "thickness": 0.28},
            "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [0,  35], "color": "rgba(192,57,43,0.15)"},
                {"range": [35, 65], "color": "rgba(230,176,60,0.10)"},
                {"range": [65,100], "color": "rgba(39,174,96,0.12)"},
            ],
            "threshold": {
                "line": {"color": "#c9a84c", "width": 2},
                "thickness": 0.8,
                "value": score,
            },
        },
        title={
            "text": f"<b>{label}</b>",
            "font": {"size": 13, "color": "#8a9ab5", "family": "DM Sans, sans-serif"},
        },
        domain={"x": [0, 1], "y": [0, 1]},
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=60, b=10, l=30, r=30),
        height=260,
        font={"color": "#f5f0e8"},
    )
    return fig

# ── Predict ───────────────────────────────────────────────────────────────────
if st.button("Analyse Credit Risk"):
    input_df = pd.DataFrame({
        "Age": [age],
        "Sex": [encoder["Sex"].transform([sex])[0]],
        "Job": [job],
        "Housing": [encoder["Housing"].transform([housing])[0]],
        "Saving accounts": [encoder["Saving accounts"].transform([saving_accounts])[0]],
        "Checking account": [encoder["Checking account"].transform([checking_account])[0]],
        "Credit amount": [credit_amount],
        "Duration": [duration],
    })

    pred = model.predict(input_df)[0]
    proba = model.predict_proba(input_df)[0]   # [prob_bad, prob_good]

    is_good = bool(pred == 1)
    confidence = round(proba[1] * 100 if is_good else proba[0] * 100, 1)
    gauge_val  = round(proba[1] * 100, 1)   # always show "good" score on gauge

    label_text = "LOW RISK" if is_good else "HIGH RISK"
    result_class = "result-good" if is_good else "result-bad"
    verdict_icon = "✦" if is_good else "✗"

    st.markdown('<div class="section-label">Assessment Result</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f'<div class="result-sub">Credit Risk Assessment</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="{result_class}">{verdict_icon} &nbsp; {label_text}</div>', unsafe_allow_html=True)

        # Gauge
        fig = build_gauge(gauge_val, "Creditworthiness Score", is_good)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        # Confidence note
        conf_color = "#27ae60" if is_good else "#e74c3c"
        st.markdown(
            f'<div style="text-align:center;font-size:0.7rem;letter-spacing:0.22em;'
            f'text-transform:uppercase;color:{conf_color};margin-top:-0.5rem;">'
            f'Model confidence &nbsp;·&nbsp; {confidence}%</div>',
            unsafe_allow_html=True,
        )

        # Risk summary pill
        summary = (
            "This applicant demonstrates strong creditworthiness indicators. Approval is recommended subject to standard verification."
            if is_good else
            "Elevated risk factors detected. Further review and collateral assessment are advised before proceeding."
        )
        bg = "rgba(39,174,96,0.08)" if is_good else "rgba(192,57,43,0.08)"
        border_col = "#27ae60" if is_good else "#e74c3c"
        st.markdown(
            f'<div style="margin-top:1.2rem;padding:1rem 1.2rem;border-left:3px solid {border_col};'
            f'background:{bg};border-radius:2px;font-size:0.82rem;line-height:1.6;color:#c8d4e8;">'
            f'{summary}</div>',
            unsafe_allow_html=True,
        )