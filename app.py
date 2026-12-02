import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from datetime import datetime

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="EduPredict AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Theme set from code (no .streamlit/config.toml needed)
for _k, _v in {
    "theme.base": "light",
    "theme.primaryColor": "#0D9488",
    "theme.backgroundColor": "#F1F5F9",
    "theme.secondaryBackgroundColor": "#FFFFFF",
    "theme.textColor": "#0F172A",
}.items():
    try:
        st._config.set_option(_k, _v)
    except Exception:
        pass

# ================= THEME =================
# Navy #0B1B33 | Teal #0D9488 | Mint #2DD4BF | Background #F1F5F9 | Card #FFFFFF
# Text #0F172A | Muted #64748B | Border #E2E8F0
# Risk: Red #E5484D | Amber #F5A524 | Green #17A673
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, .stApp, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
    background:
        radial-gradient(900px 400px at 100% -10%, rgba(13,148,136,.10), transparent 60%),
        radial-gradient(700px 400px at -10% 0%, rgba(11,27,51,.06), transparent 60%),
        #F1F5F9;
    color: #0F172A;
}
[data-testid="stHeader"] { background: transparent; }
/* keep header/toolbar (needed for the sidebar open button), hide only Deploy */
[data-testid="stAppDeployButton"], .stDeployButton { display: none !important; }
[data-testid="stExpandSidebarButton"], [data-testid="collapsedControl"] {
    display: flex !important; visibility: visible !important; opacity: 1 !important;
}
[data-testid="stExpandSidebarButton"] *, [data-testid="collapsedControl"] * { color: #0B1B33 !important; }
.block-container { max-width: 1180px; padding-top: 1.4rem; padding-bottom: 2.5rem; animation: fade .35s ease; }
@keyframes fade { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B1B33 0%, #0E2747 100%);
    border-right: 1px solid #16335A;
}
[data-testid="stSidebar"] * { color: #E8EEF6 !important; }
[data-testid="stSidebar"] hr { border-color: #1E3A63; margin: 14px 0; }
[data-testid="stSidebar"] [role="radiogroup"] { gap: 6px; }
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 11px 14px; border-radius: 11px; width: 100%; transition: .18s; cursor: pointer;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover { background: rgba(255,255,255,.07); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #0D9488, #14B8A6);
    box-shadow: 0 6px 16px rgba(13,148,136,.35);
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p { font-weight: 700; }
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child { display: none; }
.brand { display:flex; align-items:center; gap:12px; padding: 8px 4px 2px; }
.brand .logo {
    width: 44px; height: 44px; border-radius: 13px; display:flex; align-items:center; justify-content:center;
    background: linear-gradient(135deg, #0D9488, #2DD4BF); font-size: 23px;
    box-shadow: 0 6px 16px rgba(45,212,191,.35);
}
.brand .name { font-size: 20px; font-weight: 800; letter-spacing: -.3px; }
.brand .name span { color: #2DD4BF !important; }

/* ---------- Hero ---------- */
.hero {
    position: relative; overflow: hidden;
    background:
        radial-gradient(rgba(255,255,255,.10) 1px, transparent 1.5px) 0 0 / 20px 20px,
        linear-gradient(120deg, #0B1B33 0%, #0F4C5C 55%, #0D9488 100%);
    display: flex; align-items: center; gap: 20px;
    padding: 28px 32px; border-radius: 22px; margin-bottom: 26px;
    box-shadow: 0 14px 30px rgba(11,27,51,.18);
}
.hero::before, .hero::after { content:""; position:absolute; border-radius:50%; background: rgba(255,255,255,.07); }
.hero::before { width: 220px; height: 220px; right: -50px; top: -90px; }
.hero::after  { width: 140px; height: 140px; right: 120px; bottom: -80px; background: rgba(45,212,191,.12); }
.hero .h-ico {
    width: 60px; height: 60px; border-radius: 18px; flex: none; position: relative; z-index: 1;
    display:flex; align-items:center; justify-content:center; font-size: 30px;
    background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.25);
    backdrop-filter: blur(6px);
}
.hero h1 { color:#FFFFFF !important; font-size: 28px !important; margin:0; font-weight: 800 !important; letter-spacing:-.4px; position:relative; z-index:1; }
.hero p  { color:#CFEFEC !important; font-size: 14px; margin: 6px 0 0; position:relative; z-index:1; }

/* ---------- Headings / section headers ---------- */
h1, h2, h3, h4 { color: #0B1B33 !important; font-weight: 700 !important; }
.sec { display:flex; align-items:center; gap:11px; font-size: 17px; font-weight: 700; color:#0B1B33; margin: 2px 0 14px; }
.sec .ico {
    width: 34px; height: 34px; border-radius: 10px; display:flex; align-items:center; justify-content:center;
    background: #E6F6F4; font-size: 17px;
}

/* ---------- Cards ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF; border: 1px solid #E2E8F0 !important; border-radius: 18px;
    box-shadow: 0 2px 8px rgba(15,23,42,.04); padding: 6px 8px;
}
[data-testid="stForm"] { background: transparent; border: none; padding: 0; }

/* KPI cards */
.kpi {
    background:#FFFFFF; border:1px solid #E2E8F0; border-radius:18px; padding: 18px 20px;
    box-shadow: 0 2px 8px rgba(15,23,42,.04); display:flex; align-items:center; gap:15px;
    transition: .2s; position: relative; overflow: hidden;
}
.kpi:hover { transform: translateY(-3px); box-shadow: 0 12px 24px rgba(15,23,42,.09); }
.kpi::after { content:""; position:absolute; left:0; top:0; bottom:0; width:4px; background: var(--c); }
.kpi .ico {
    width: 50px; height: 50px; border-radius: 14px; display:flex; align-items:center; justify-content:center;
    font-size: 24px; background: color-mix(in srgb, var(--c) 14%, white);
}
.kpi .lbl { font-size: 12px; font-weight: 600; color:#64748B; text-transform: uppercase; letter-spacing:.6px; }
.kpi .val { font-size: 28px; font-weight: 800; color:#0B1B33; line-height: 1.15; }

/* ---------- Labels & inputs ---------- */
[data-testid="stWidgetLabel"] p { color:#334155 !important; font-size: 13px !important; font-weight: 600 !important; }
[data-baseweb="select"] > div, [data-testid="stNumberInput"] input, [data-testid="stNumberInput"] > div > div {
    background: #F8FAFC !important; border: 1px solid #CBD5E1 !important; border-radius: 11px !important; color:#0F172A !important;
}
[data-baseweb="select"] > div:hover { border-color:#0D9488 !important; }
[data-baseweb="select"] > div:focus-within, [data-testid="stNumberInput"] input:focus {
    border-color:#0D9488 !important; box-shadow: 0 0 0 3px rgba(13,148,136,.15) !important;
}
[data-baseweb="select"] span { color:#0F172A !important; }
[data-baseweb="popover"] [role="listbox"], [data-baseweb="menu"] { background:#FFFFFF !important; border-radius: 11px; }
[data-baseweb="menu"] li { color:#0F172A !important; }
[data-baseweb="menu"] li:hover { background:#E6F6F4 !important; }
[data-testid="stMain"] [role="radiogroup"] label p { color:#0F172A !important; font-size: 14px; }

/* Accent recolor (red -> teal) */
[data-baseweb="slider"] { filter: hue-rotate(175deg) saturate(.85); }
[data-baseweb="checkbox"] > div:first-child { filter: hue-rotate(175deg) saturate(.85); }
[data-baseweb="radio"] > div:first-child { filter: hue-rotate(175deg) saturate(.85); }

/* ---------- Buttons ---------- */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
    background: linear-gradient(90deg, #0D9488, #14B8A6) !important; color:#FFFFFF !important;
    border: none !important; border-radius: 12px !important; font-weight: 700 !important;
    min-height: 46px; transition: .18s; box-shadow: 0 6px 16px rgba(13,148,136,.28);
}
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-2px); box-shadow: 0 10px 22px rgba(13,148,136,.38);
}
.stFormSubmitButton > button { min-height: 52px; font-size: 16px !important; }
.stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p { color:#FFFFFF !important; }

/* ---------- Result ---------- */
.res-grade { font-size: 58px; font-weight: 800; color:#0B1B33; line-height: 1; letter-spacing:-1.5px; }
.res-grade small { font-size: 20px; color:#64748B; font-weight: 600; letter-spacing: 0; }
.res-lbl { font-size: 12px; font-weight: 700; color:#64748B; text-transform: uppercase; letter-spacing:.8px; margin-bottom: 6px; }
.badge { display:inline-block; padding: 7px 18px; border-radius: 999px; font-weight: 700; font-size: 14px; margin: 14px 0 12px; }
.badge.high { background:#FDE8E9; color:#B42318; }
.badge.med  { background:#FEF3D7; color:#9A6700; }
.badge.low  { background:#DDF5EA; color:#0B7A53; }
.note { font-size: 14px; color:#475569; line-height: 1.55; }

/* ---------- Empty state ---------- */
.empty { text-align:center; padding: 38px 10px; color:#64748B; }
.empty .e-ico { font-size: 40px; margin-bottom: 8px; opacity: .85; }
.empty .e-txt { font-size: 14px; font-weight: 500; }


/* ---------- Extra polish ---------- */
.sec .step {
    margin-left: auto; font-size: 11px; font-weight: 700; color:#0F766E; background:#E6F6F4;
    padding: 4px 11px; border-radius: 999px; letter-spacing:.4px;
}
.sec { padding-bottom: 12px; border-bottom: 1px dashed #E2E8F0; }

/* Pill-style radios (main area) */
[data-testid="stMain"] [data-testid="stRadio"] [role="radiogroup"] { gap: 8px; }
[data-testid="stMain"] [data-testid="stRadio"] label {
    background:#F1F5F9; border:1px solid #E2E8F0; padding: 6px 15px; border-radius: 999px;
    margin: 0; transition: .15s; cursor: pointer;
}
[data-testid="stMain"] [data-testid="stRadio"] label:hover { border-color:#0D9488; background:#F0FBF9; }
[data-testid="stMain"] [data-testid="stRadio"] label > div:first-child { display: none; }
[data-testid="stMain"] [data-testid="stRadio"] label:has(input:checked) {
    background:#0D9488; border-color:#0D9488; box-shadow: 0 4px 12px rgba(13,148,136,.28);
}
[data-testid="stMain"] [data-testid="stRadio"] label:has(input:checked) p { color:#FFFFFF !important; font-weight: 700; }

/* Toggle chips */
[data-testid="stToggle"] {
    background:#F8FAFC; border:1px solid #E2E8F0; padding: 9px 13px; border-radius: 12px;
    margin-bottom: 6px; transition: .15s;
}
[data-testid="stToggle"]:hover { border-color:#0D9488; background:#F0FBF9; }
[data-testid="stToggle"] p { font-weight: 600 !important; color:#334155 !important; }

/* Result progress bar */
.bar { height: 10px; background:#E2E8F0; border-radius: 999px; overflow: hidden; margin: 6px 0 4px; }
.bar > div { height: 100%; border-radius: 999px; }
.accent { height: 5px; width: 64px; border-radius: 5px; margin-bottom: 16px; }

/* Dataframe + scrollbar */
[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; border: 1px solid #E2E8F0; }
::-webkit-scrollbar { width: 9px; height: 9px; }
::-webkit-scrollbar-thumb { background:#CBD5E1; border-radius: 9px; }
::-webkit-scrollbar-thumb:hover { background:#94A3B8; }

/* Submit button shimmer */
.stFormSubmitButton > button {
    background-size: 200% 100% !important;
    background-image: linear-gradient(90deg, #0D9488, #14B8A6, #0D9488) !important;
}
.stFormSubmitButton > button:hover { background-position: 100% 0 !important; }

hr { border-color:#E2E8F0 !important; }
</style>
""", unsafe_allow_html=True)


# ================= MODEL =================
@st.cache_resource
def load_model():
    return joblib.load("student_performance_pipeline.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()

if "history" not in st.session_state:
    st.session_state.history = []


# ================= HELPERS =================
def hero(title, subtitle="", icon="🎓"):
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(f'<div class="hero"><div class="h-ico">{icon}</div><div><h1>{title}</h1>{sub}</div></div>',
                unsafe_allow_html=True)

def sec(icon, title, step=""):
    chip = f'<span class="step">{step}</span>' if step else ""
    st.markdown(f'<div class="sec"><span class="ico">{icon}</span>{title}{chip}</div>', unsafe_allow_html=True)

def kpi(icon, label, value, color):
    return (f'<div class="kpi" style="--c:{color}"><div class="ico">{icon}</div>'
            f'<div><div class="lbl">{label}</div><div class="val">{value}</div></div></div>')

def empty(icon, text):
    st.markdown(f'<div class="empty"><div class="e-ico">{icon}</div><div class="e-txt">{text}</div></div>',
                unsafe_allow_html=True)

def classify_risk(grade):
    if grade < 10:
        return "High Risk"
    if grade < 12:
        return "Medium Risk"
    return "Low Risk"

def yn(value):
    return "yes" if value else "no"

RISK_COLORS = {"High Risk": "#E5484D", "Medium Risk": "#F5A524", "Low Risk": "#17A673"}
RISK_CLASS = {"High Risk": "high", "Medium Risk": "med", "Low Risk": "low"}
RISK_NOTE = {
    "High Risk": "Needs additional academic support and close follow-up.",
    "Medium Risk": "Would benefit from extra guidance to improve results.",
    "Low Risk": "Performance is satisfactory. Keep up the good work.",
}

EDU = {0: "None", 1: "Primary (4th)", 2: "5th–9th grade", 3: "Secondary", 4: "Higher"}
TRAVEL = {1: "< 15 min", 2: "15–30 min", 3: "30–60 min", 4: "> 1 hour"}
STUDY = {1: "< 2 hrs", 2: "2–5 hrs", 3: "5–10 hrs", 4: "> 10 hrs"}
JOBS = ["teacher", "health", "services", "at_home", "other"]
job_fmt = lambda x: x.replace("_", " ").title()


# ================= SIDEBAR =================
with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="logo">🎓</div>
        <div class="name">EduPredict <span>AI</span></div>
    </div>
    """, unsafe_allow_html=True)
    st.divider()
    page = st.radio(
        "Navigation",
        ["📊  Overview", "🧮  Predict Student", "🕘  History"],
        label_visibility="collapsed"
    )

    # Developer credit and copyright
    st.markdown("""
    <div style="
        margin-top: 28px;
        padding-top: 14px;
        border-top: 1px solid #1E3A63;
        text-align: center;
    ">
        <div style="font-size: 11px; color: #AABBCD !important;">
            Developed by
        </div>
        <div style="
            font-size: 13px;
            font-weight: 700;
            color: #FFFFFF !important;
            margin-top: 5px;
        ">
            MD SHAKIB HASAN SHAFIN
        </div>
        <div style="font-size: 10px; color: #AABBCD !important; margin-top: 7px;">
            © 2026 Shafin. All Rights Reserved.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ================= OVERVIEW =================
if page.endswith("Overview"):
    hero("Dashboard", "Prediction and academic risk overview", "📊")

    history = st.session_state.history
    total = len(history)
    high = sum(x["Risk Level"] == "High Risk" for x in history)
    medium = sum(x["Risk Level"] == "Medium Risk" for x in history)
    low = sum(x["Risk Level"] == "Low Risk" for x in history)
    avg = sum(x["Predicted Grade"] for x in history) / total if total else 0

    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(kpi("🎯", "Predictions", total, "#0D9488"), unsafe_allow_html=True)
    k2.markdown(kpi("📈", "Average Grade", f"{avg:.1f}<span style='font-size:15px;color:#64748B'> /20</span>", "#3B82F6"), unsafe_allow_html=True)
    k3.markdown(kpi("⚠️", "High Risk", high, "#E5484D"), unsafe_allow_html=True)
    k4.markdown(kpi("✅", "Low Risk", low, "#17A673"), unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1, 1.25])

    with left:
        with st.container(border=True):
            sec("🥧", "Risk Distribution")
            if total:
                fig = go.Figure(go.Pie(
                    labels=["High", "Medium", "Low"],
                    values=[high, medium, low],
                    hole=0.66, sort=False,
                    marker=dict(colors=["#E5484D", "#F5A524", "#17A673"],
                                line=dict(color="#FFFFFF", width=3)),
                    textinfo="percent", textfont=dict(color="#FFFFFF", size=13)
                ))
                fig.update_layout(
                    height=300, paper_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#0F172A", family="Inter"),
                    margin=dict(t=10, b=10, l=10, r=10),
                    legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"),
                    annotations=[dict(text=f"<b>{total}</b><br><span style='font-size:12px;color:#64748B'>total</span>",
                                      x=0.5, y=0.5, showarrow=False, font=dict(size=26, color="#0B1B33"))]
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                empty("📭", "No data yet")

    with right:
        with st.container(border=True):
            sec("📉", "Grade Trend")
            if total >= 2:
                grades = [x["Predicted Grade"] for x in history]
                fig = go.Figure()
                fig.add_hrect(y0=0, y1=10, fillcolor="#FDE8E9", opacity=.6, line_width=0)
                fig.add_hrect(y0=10, y1=12, fillcolor="#FEF3D7", opacity=.7, line_width=0)
                fig.add_hrect(y0=12, y1=20, fillcolor="#DDF5EA", opacity=.5, line_width=0)
                fig.add_trace(go.Scatter(
                    x=list(range(1, total + 1)), y=grades, mode="lines+markers",
                    line=dict(color="#0D9488", width=3, shape="spline"),
                    marker=dict(size=9, color="#FFFFFF", line=dict(color="#0D9488", width=3))
                ))
                fig.update_layout(
                    height=300, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#0F172A", family="Inter"), showlegend=False,
                    margin=dict(t=10, b=10, l=10, r=10),
                    xaxis=dict(showgrid=False, dtick=1, title=None),
                    yaxis=dict(range=[0, 20], gridcolor="#E2E8F0", title=None)
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                empty("📈", "Make at least 2 predictions")

    st.write("")
    with st.container(border=True):
        sec("🕘", "Recent Predictions")
        if history:
            st.dataframe(
                pd.DataFrame(history).tail(6).iloc[::-1],
                use_container_width=True, hide_index=True,
                column_config={"Predicted Grade": st.column_config.ProgressColumn(
                    "Predicted Grade", min_value=0, max_value=20, format="%.2f")}
            )
        else:
            empty("📭", "No data yet")


# ================= PREDICT =================
elif page.endswith("Predict Student"):
    hero("Predict Student", "Final mathematics grade prediction", "🧮")

    with st.form("student_form"):

        with st.container(border=True):
            sec("👤", "Personal", "1 / 4")
            a, b, c = st.columns(3)
            with a:
                school = st.radio("School", ["GP", "MS"], horizontal=True)
                sex = st.radio("Gender", ["F", "M"], horizontal=True,
                               format_func=lambda x: {"F": "Female", "M": "Male"}[x])
                age = st.slider("Age", 15, 22, 17)
            with b:
                address = st.radio("Home Area", ["U", "R"], horizontal=True,
                                   format_func=lambda x: {"U": "Urban", "R": "Rural"}[x])
                famsize = st.radio("Family Size", ["LE3", "GT3"], horizontal=True,
                                   format_func=lambda x: {"LE3": "3 or less", "GT3": "Over 3"}[x])
                Pstatus = st.radio("Parents", ["T", "A"], horizontal=True,
                                   format_func=lambda x: {"T": "Together", "A": "Apart"}[x])
            with c:
                guardian = st.radio("Guardian", ["mother", "father", "other"], horizontal=True,
                                    format_func=str.title)
                reason = st.selectbox("Reason for School", ["course", "reputation", "home", "other"],
                                      format_func=str.title)

        with st.container(border=True):
            sec("👨‍👩‍👧", "Family", "2 / 4")
            a, b, c = st.columns(3)
            with a:
                Medu = st.selectbox("Mother's Education", list(EDU), index=3, format_func=EDU.get)
                Mjob = st.selectbox("Mother's Job", JOBS, index=4, format_func=job_fmt)
            with b:
                Fedu = st.selectbox("Father's Education", list(EDU), index=3, format_func=EDU.get)
                Fjob = st.selectbox("Father's Job", JOBS, index=4, format_func=job_fmt)
            with c:
                famsup = st.toggle("Family Support", value=True)
                schoolsup = st.toggle("School Support", value=False)
                paid = st.toggle("Paid Extra Classes", value=False)

        with st.container(border=True):
            sec("📚", "Academic", "3 / 4")
            a, b, c = st.columns(3)
            with a:
                studytime = st.select_slider("Weekly Study Time", list(STUDY), value=2, format_func=STUDY.get)
                traveltime = st.select_slider("Travel Time", list(TRAVEL), value=1, format_func=TRAVEL.get)
            with b:
                failures = st.slider("Past Failures", 0, 3, 0)
                absences = st.number_input("Absences", 0, 100, 0)
            with c:
                higher = st.toggle("Wants Higher Education", value=True)
                activities = st.toggle("Extra Activities", value=True)
                nursery = st.toggle("Attended Nursery", value=True)
                internet = st.toggle("Internet at Home", value=True)

        with st.container(border=True):
            sec("🌿", "Lifestyle", "4 / 4")
            a, b, c = st.columns(3)
            with a:
                famrel = st.slider("Family Relationship", 1, 5, 4)
                freetime = st.slider("Free Time", 1, 5, 3)
            with b:
                goout = st.slider("Going Out", 1, 5, 3)
                health = st.slider("Health", 1, 5, 3)
            with c:
                Dalc = st.slider("Alcohol (Weekdays)", 1, 5, 1)
                Walc = st.slider("Alcohol (Weekends)", 1, 5, 2)
                romantic = st.toggle("In a Relationship", value=False)

        submitted = st.form_submit_button("✨  Predict", use_container_width=True)

    if submitted:
        student_data = pd.DataFrame([{
            "school": school, "sex": sex, "age": age, "address": address,
            "famsize": famsize, "Pstatus": Pstatus, "Medu": Medu, "Fedu": Fedu,
            "Mjob": Mjob, "Fjob": Fjob, "reason": reason, "guardian": guardian,
            "traveltime": traveltime, "studytime": studytime, "failures": failures,
            "schoolsup": yn(schoolsup), "famsup": yn(famsup), "paid": yn(paid),
            "activities": yn(activities), "nursery": yn(nursery),
            "higher": yn(higher), "internet": yn(internet),
            "romantic": yn(romantic), "famrel": famrel, "freetime": freetime,
            "goout": goout, "Dalc": Dalc, "Walc": Walc, "health": health,
            "absences": absences
        }])

        prediction = float(model.predict(student_data)[0])
        risk = classify_risk(prediction)

        st.session_state.history.append({
            "Date": datetime.now().strftime("%d %b %Y, %I:%M %p"),
            "Predicted Grade": round(prediction, 2),
            "Risk Level": risk
        })

        st.toast(f"Predicted grade: {prediction:.2f} / 20", icon="✅")
        st.write("")
        with st.container(border=True):
            left, right = st.columns([1, 1.1])
            with left:
                st.markdown(
                    f'<div style="padding:14px 10px 10px 14px">'
                    f'<div class="accent" style="background:{RISK_COLORS[risk]}"></div>'
                    f'<div class="res-lbl">Predicted Final Grade</div>'
                    f'<div class="res-grade">{prediction:.2f}<small> / 20</small></div>'
                    f'<div class="bar"><div style="width:{max(0, min(100, prediction / 20 * 100)):.0f}%;background:{RISK_COLORS[risk]}"></div></div>'
                    f'<span class="badge {RISK_CLASS[risk]}">{risk}</span>'
                    f'<div class="note">{RISK_NOTE[risk]}</div></div>',
                    unsafe_allow_html=True
                )
            with right:
                gauge = go.Figure(go.Indicator(
                    mode="gauge",
                    value=max(0, min(20, prediction)),
                    gauge={
                        "axis": {"range": [0, 20], "tickcolor": "#94A3B8"},
                        "bar": {"color": RISK_COLORS[risk], "thickness": 0.28},
                        "bgcolor": "#FFFFFF", "borderwidth": 0,
                        "steps": [
                            {"range": [0, 10], "color": "#FDE8E9"},
                            {"range": [10, 12], "color": "#FEF3D7"},
                            {"range": [12, 20], "color": "#DDF5EA"},
                        ],
                    }
                ))
                gauge.update_layout(
                    height=230, paper_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#0F172A", family="Inter"),
                    margin=dict(t=25, b=5, l=25, r=25)
                )
                st.plotly_chart(gauge, use_container_width=True)


# ================= HISTORY =================
else:
    hero("History", "All prediction records", "🕘")

    if st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)

        with st.container(border=True):
            st.dataframe(
                history_df.iloc[::-1], use_container_width=True, hide_index=True,
                column_config={"Predicted Grade": st.column_config.ProgressColumn(
                    "Predicted Grade", min_value=0, max_value=20, format="%.2f")}
            )

        a, b, _ = st.columns([1, 1, 3])
        a.download_button(
            "⬇  Download CSV",
            data=history_df.to_csv(index=False).encode("utf-8"),
            file_name="student_prediction_report.csv",
            mime="text/csv",
            use_container_width=True
        )
        if b.button("🗑  Clear", use_container_width=True):
            st.session_state.history = []
            st.rerun()
    else:
        with st.container(border=True):
            empty("📭", "No records yet")
