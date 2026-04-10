"""
╔══════════════════════════════════════════════════════════════╗
║        ADVANCED BANK LOAN ANALYTICS DASHBOARD               ║
║        Built with Streamlit + Plotly + Pandas               ║
╚══════════════════════════════════════════════════════════════╝

SETUP:
    pip install streamlit pandas plotly numpy

RUN:
    streamlit run bank_loan_dashboard.py

USAGE:
    Place your CSV file (financial_loan.csv) in the same directory,
    OR use the sidebar file uploader to load it dynamically.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Bank Loan Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS  — Dark financial theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=JetBrains+Mono:wght@300;400;500&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: #0a0d14;
    color: #e2e8f0;
}
.stApp { background-color: #0a0d14; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f1623 0%, #0a0d14 100%);
    border-right: 1px solid #1e2a3a;
}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stSlider label {
    color: #64748b !important;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Metric Cards ── */
.metric-card {
    background: linear-gradient(135deg, #0f1a2e 0%, #111827 100%);
    border: 1px solid #1e3a5f;
    border-radius: 12px;
    padding: 20px 24px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}
.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(59,130,246,0.15);
}
.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #3b82f6, #06b6d4);
}
.metric-card.green::before { background: linear-gradient(90deg, #10b981, #34d399); }
.metric-card.red::before   { background: linear-gradient(90deg, #ef4444, #f97316); }
.metric-card.purple::before{ background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
.metric-card.amber::before { background: linear-gradient(90deg, #f59e0b, #fbbf24); }

.metric-label {
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #64748b;
    margin-bottom: 6px;
}
.metric-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.8rem;
    font-weight: 500;
    color: #f1f5f9;
    line-height: 1;
}
.metric-sub {
    font-size: 0.72rem;
    color: #475569;
    margin-top: 8px;
    font-family: 'JetBrains Mono', monospace;
}
.metric-badge {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 20px;
    font-size: 0.65rem;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
}
.badge-up   { background: rgba(16,185,129,0.15); color: #34d399; }
.badge-down { background: rgba(239,68,68,0.15);  color: #f87171; }

/* ── Section Headers ── */
.section-header {
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    color: #3b82f6;
    margin: 28px 0 14px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid #1e2a3a;
}

/* ── Chart Containers ── */
.chart-box {
    background: #0f1623;
    border: 1px solid #1e2a3a;
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 16px;
}

/* ── Tab styling ── */
.stTabs [data-baseweb="tab-list"] {
    background: #0f1623;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
    border: 1px solid #1e2a3a;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 8px;
    color: #64748b;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    padding: 8px 20px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1e3a5f, #1e2a3a) !important;
    color: #60a5fa !important;
}

/* ── DataFrame ── */
[data-testid="stDataFrame"] {
    background: #0f1623;
    border: 1px solid #1e2a3a;
    border-radius: 10px;
}

/* ── Divider ── */
hr { border-color: #1e2a3a; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #0a0d14; }
::-webkit-scrollbar-thumb { background: #1e3a5f; border-radius: 3px; }

/* ── Title banner ── */
.dashboard-title {
    background: linear-gradient(135deg, #0f1a2e 0%, #0a0d14 100%);
    border: 1px solid #1e3a5f;
    border-radius: 14px;
    padding: 22px 28px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.dashboard-title::after {
    content: '◈';
    position: absolute;
    right: 28px; top: 50%;
    transform: translateY(-50%);
    font-size: 3rem;
    color: rgba(59,130,246,0.1);
}
.dashboard-title h1 {
    font-size: 1.6rem;
    font-weight: 800;
    margin: 0;
    background: linear-gradient(90deg, #60a5fa, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.dashboard-title p {
    font-size: 0.78rem;
    color: #475569;
    margin: 4px 0 0 0;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.05em;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PLOTLY DARK THEME DEFAULTS
# ─────────────────────────────────────────────
CHART_BG      = "#0f1623"
PAPER_BG      = "#0f1623"
GRID_COLOR    = "#1e2a3a"
TEXT_COLOR     = "#94a3b8"
FONT_FAMILY   = "JetBrains Mono, monospace"
BLUE_PALETTE  = ["#3b82f6","#60a5fa","#93c5fd","#bfdbfe","#dbeafe"]
MULTI_PALETTE = ["#3b82f6","#10b981","#f59e0b","#ef4444","#8b5cf6","#06b6d4","#f97316","#ec4899"]

def base_layout(title="", height=350):
    return dict(
        title=dict(text=title, font=dict(size=13, color="#94a3b8", family=FONT_FAMILY), x=0.01),
        plot_bgcolor=CHART_BG, paper_bgcolor=PAPER_BG,
        font=dict(color=TEXT_COLOR, family=FONT_FAMILY, size=11),
        margin=dict(l=20, r=20, t=40, b=20),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor=GRID_COLOR, font=dict(size=10)),
        xaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR),
        yaxis=dict(gridcolor=GRID_COLOR, zerolinecolor=GRID_COLOR),
    )

# ─────────────────────────────────────────────
# DATA LOADING & PREPROCESSING
# ─────────────────────────────────────────────
@st.cache_data(show_spinner="Loading loan data…")
def load_data(file):
    df = pd.read_csv(file)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Parse dates
    for col in ["issue_date", "last_payment_date", "last_credit_pull_date", "next_payment_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], dayfirst=True, errors="coerce")

    # Derived columns
    if "issue_date" in df.columns:
        df["issue_month"] = df["issue_date"].dt.month
        df["issue_month_name"] = df["issue_date"].dt.strftime("%b")
        df["issue_year"]  = df["issue_date"].dt.year
        df["issue_quarter"] = df["issue_date"].dt.quarter

    if "loan_status" in df.columns:
        df["good_bad"] = df["loan_status"].apply(
            lambda x: "Good" if str(x).lower() in ["fully paid", "current"] else "Bad"
        )

    if "int_rate" in df.columns:
        df["int_rate_pct"] = df["int_rate"] * 100 if df["int_rate"].max() < 2 else df["int_rate"]

    if "dti" in df.columns:
        df["dti_pct"] = df["dti"] * 100 if df["dti"].max() < 2 else df["dti"]

    return df

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏦 Loan Analytics")
    st.markdown("<hr style='border-color:#1e2a3a;margin:8px 0 16px'>", unsafe_allow_html=True)

    uploaded = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
    st.caption("↑ Upload your financial_loan.csv  or use default")

    try:
        if uploaded:
            df_raw = load_data(uploaded)
        else:
            df_raw = load_data("financial_loan.csv")
        data_ok = True
    except Exception:
        data_ok = False
        df_raw = None

    if data_ok and df_raw is not None:
        st.markdown("<div class='section-header'>FILTERS</div>", unsafe_allow_html=True)

        states = ["All"] + sorted(df_raw["address_state"].dropna().unique().tolist()) \
            if "address_state" in df_raw.columns else ["All"]
        sel_state = st.selectbox("State", states)

        grades = ["All"] + sorted(df_raw["grade"].dropna().unique().tolist()) \
            if "grade" in df_raw.columns else ["All"]
        sel_grade = st.selectbox("Grade", grades)

        purposes = ["All"] + sorted(df_raw["purpose"].dropna().unique().tolist()) \
            if "purpose" in df_raw.columns else ["All"]
        sel_purpose = st.selectbox("Purpose", purposes)

        statuses = ["All"] + sorted(df_raw["loan_status"].dropna().unique().tolist()) \
            if "loan_status" in df_raw.columns else ["All"]
        sel_status = st.selectbox("Loan Status", statuses)

        good_bad_opts = ["All", "Good", "Bad"]
        sel_goodbad = st.selectbox("Good vs Bad Loan", good_bad_opts)

        if "loan_amount" in df_raw.columns:
            mn, mx = int(df_raw["loan_amount"].min()), int(df_raw["loan_amount"].max())
            sel_amount = st.slider("Loan Amount ($)", mn, mx, (mn, mx), step=500)
        else:
            sel_amount = None

        if "int_rate_pct" in df_raw.columns:
            ir_min = float(df_raw["int_rate_pct"].min())
            ir_max = float(df_raw["int_rate_pct"].max())
            sel_rate = st.slider("Interest Rate (%)", ir_min, ir_max, (ir_min, ir_max), step=0.1)
        else:
            sel_rate = None

        st.markdown("<div class='section-header'>DISPLAY</div>", unsafe_allow_html=True)
        chart_height = st.slider("Chart Height", 280, 520, 360, 20)
        show_table = st.checkbox("Show Raw Data Table", False)

        # Apply filters
        df = df_raw.copy()
        if sel_state  != "All": df = df[df["address_state"] == sel_state]
        if sel_grade  != "All": df = df[df["grade"] == sel_grade]
        if sel_purpose!= "All": df = df[df["purpose"] == sel_purpose]
        if sel_status != "All": df = df[df["loan_status"] == sel_status]
        if sel_goodbad!= "All": df = df[df["good_bad"] == sel_goodbad]
        if sel_amount and "loan_amount" in df.columns:
            df = df[df["loan_amount"].between(*sel_amount)]
        if sel_rate and "int_rate_pct" in df.columns:
            df = df[df["int_rate_pct"].between(*sel_rate)]

        st.markdown("<hr style='border-color:#1e2a3a;'>", unsafe_allow_html=True)
        st.metric("Filtered Records", f"{len(df):,}", delta=f"{len(df)-len(df_raw):,}")

# ─────────────────────────────────────────────
# MAIN CONTENT
# ─────────────────────────────────────────────
if not data_ok or df_raw is None:
    st.error("⚠️  Could not load data. Please upload your `financial_loan.csv` in the sidebar.")
    st.stop()

# Title
st.markdown("""
<div class='dashboard-title'>
  <h1>BANK LOAN ANALYTICS DASHBOARD</h1>
  <p>Advanced multi-dimensional insights • Real-time filtering • Portfolio intelligence</p>
</div>
""", unsafe_allow_html=True)

# ── KPI METRICS ──────────────────────────────
total_apps    = len(df)
total_funded  = df["loan_amount"].sum()     if "loan_amount"   in df.columns else 0
total_recv    = df["total_payment"].sum()   if "total_payment"  in df.columns else 0
avg_rate      = df["int_rate_pct"].mean()   if "int_rate_pct"   in df.columns else 0
avg_dti       = df["dti_pct"].mean()        if "dti_pct"        in df.columns else 0
avg_income    = df["annual_income"].mean()  if "annual_income"  in df.columns else 0
avg_loan      = df["loan_amount"].mean()    if "loan_amount"    in df.columns else 0
avg_install   = df["installment"].mean()    if "installment"    in df.columns else 0

good_pct = (df[df["good_bad"]=="Good"].shape[0] / len(df) * 100) if "good_bad" in df.columns and len(df) else 0
bad_pct  = 100 - good_pct

def fmt_m(v): return f"${v/1e6:.1f}M" if v >= 1e6 else f"${v/1e3:.1f}K"

def kpi_card(label, value, sub="", cls=""):
    return f"""
    <div class='metric-card {cls}'>
      <div class='metric-label'>{label}</div>
      <div class='metric-value'>{value}</div>
      <div class='metric-sub'>{sub}</div>
    </div>"""

c1,c2,c3,c4,c5 = st.columns(5)
with c1: st.markdown(kpi_card("Total Applications", f"{total_apps:,}", "all filtered records"), unsafe_allow_html=True)
with c2: st.markdown(kpi_card("Total Funded", fmt_m(total_funded), "disbursed capital", "green"), unsafe_allow_html=True)
with c3: st.markdown(kpi_card("Total Received", fmt_m(total_recv), "cash inflows", "green"), unsafe_allow_html=True)
with c4: st.markdown(kpi_card("Avg Interest Rate", f"{avg_rate:.2f}%", "cost of lending", "amber"), unsafe_allow_html=True)
with c5: st.markdown(kpi_card("Avg DTI", f"{avg_dti:.2f}%", "debt-to-income ratio", "purple"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
c6,c7,c8,c9 = st.columns(4)
with c6: st.markdown(kpi_card("Good Loans", f"{good_pct:.1f}%", "fully paid + current"), unsafe_allow_html=True)
with c7: st.markdown(kpi_card("Bad Loans",  f"{bad_pct:.1f}%",  "charged off", "red"), unsafe_allow_html=True)
with c8: st.markdown(kpi_card("Avg Loan Size", fmt_m(avg_loan), "per application"), unsafe_allow_html=True)
with c9: st.markdown(kpi_card("Avg Monthly Install", f"${avg_install:,.0f}", "borrower payment", "purple"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TABS
# ─────────────────────────────────────────────
tabs = st.tabs(["📊 Summary", "🗺️ Overview", "📈 Trends", "🔬 Risk Analysis", "🔗 Correlations", "📋 Details"])

# ════════════════════════════════════════════
# TAB 1 — SUMMARY
# ════════════════════════════════════════════
with tabs[0]:
    col1, col2 = st.columns(2)

    # Good vs Bad Donut
    with col1:
        if "good_bad" in df.columns:
            gb = df["good_bad"].value_counts().reset_index()
            gb.columns = ["type","count"]
            fig = go.Figure(go.Pie(
                labels=gb["type"], values=gb["count"],
                hole=0.65,
                marker=dict(colors=["#10b981","#ef4444"], line=dict(color=CHART_BG, width=2)),
                textfont=dict(color="#e2e8f0", size=12),
            ))
            fig.update_layout(**base_layout("Good vs Bad Loans", chart_height))
            fig.add_annotation(text=f"<b>{good_pct:.1f}%</b><br>Good", x=0.5, y=0.5,
                               font=dict(size=16, color="#10b981"), showarrow=False)
            st.plotly_chart(fig, use_container_width=True)

    # Loan Status Breakdown
    with col2:
        if "loan_status" in df.columns:
            ls = df["loan_status"].value_counts().reset_index()
            ls.columns = ["status","count"]
            fig = px.bar(ls, x="count", y="status", orientation="h",
                         color="status", color_discrete_sequence=MULTI_PALETTE,
                         text="count")
            fig.update_traces(texttemplate="%{text:,}", textposition="outside",
                              textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Loan Status Distribution", chart_height),
                              showlegend=False, yaxis_title="", xaxis_title="Applications")
            st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    # Grade Distribution
    with col3:
        if "grade" in df.columns:
            gd = df["grade"].value_counts().sort_index().reset_index()
            gd.columns = ["grade","count"]
            fig = px.bar(gd, x="grade", y="count",
                         color="grade", color_discrete_sequence=MULTI_PALETTE, text="count")
            fig.update_traces(texttemplate="%{text:,}", textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Applications by Grade", chart_height), showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

    # Funded vs Received by Grade
    with col4:
        if "grade" in df.columns and "loan_amount" in df.columns:
            gr_grp = df.groupby("grade").agg(
                funded=("loan_amount","sum"), received=("total_payment","sum")
            ).reset_index()
            fig = go.Figure()
            fig.add_trace(go.Bar(name="Funded", x=gr_grp["grade"], y=gr_grp["funded"],
                                 marker_color="#3b82f6", text=gr_grp["funded"].apply(fmt_m),
                                 textfont=dict(color="#94a3b8"), textposition="outside"))
            fig.add_trace(go.Bar(name="Received", x=gr_grp["grade"], y=gr_grp["received"],
                                 marker_color="#10b981", text=gr_grp["received"].apply(fmt_m),
                                 textfont=dict(color="#94a3b8"), textposition="outside"))
            fig.update_layout(**base_layout("Funded vs Received by Grade", chart_height), barmode="group")
            st.plotly_chart(fig, use_container_width=True)

    # Loan Status Table
    if "loan_status" in df.columns:
        st.markdown("<div class='section-header'>LOAN STATUS SUMMARY TABLE</div>", unsafe_allow_html=True)
        tbl = df.groupby("loan_status").agg(
            Applications=("id","count"),
            Funded_Amt=("loan_amount","sum"),
            Received_Amt=("total_payment","sum"),
            Avg_Interest=("int_rate_pct","mean"),
            Avg_DTI=("dti_pct","mean"),
        ).reset_index()
        tbl["Funded_Amt"]  = tbl["Funded_Amt"].apply(fmt_m)
        tbl["Received_Amt"]= tbl["Received_Amt"].apply(fmt_m)
        tbl["Avg_Interest"] = tbl["Avg_Interest"].apply(lambda x: f"{x:.2f}%")
        tbl["Avg_DTI"]      = tbl["Avg_DTI"].apply(lambda x: f"{x:.2f}%")
        tbl.columns = ["Loan Status","Applications","Funded Amount","Received Amount","Avg Interest","Avg DTI"]
        st.dataframe(tbl, use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 2 — OVERVIEW
# ════════════════════════════════════════════
with tabs[1]:
    col1, col2 = st.columns([2, 1])

    # Monthly trend line
    with col1:
        if "issue_month" in df.columns:
            month_map = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
                         7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
            monthly = df.groupby("issue_month").agg(
                apps=("id","count"),
                funded=("loan_amount","sum"),
                received=("total_payment","sum")
            ).reset_index()
            monthly["month_name"] = monthly["issue_month"].map(month_map)
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            fig.add_trace(go.Scatter(
                x=monthly["month_name"], y=monthly["apps"],
                mode="lines+markers+text",
                name="Applications",
                line=dict(color="#3b82f6", width=2),
                marker=dict(size=7, color="#60a5fa"),
                text=monthly["apps"].apply(lambda x: f"{x/1000:.1f}K"),
                textposition="top center",
                textfont=dict(color="#60a5fa", size=10),
                fill="tozeroy", fillcolor="rgba(59,130,246,0.08)",
            ), secondary_y=False)
            fig.add_trace(go.Scatter(
                x=monthly["month_name"], y=monthly["funded"],
                mode="lines+markers", name="Funded ($)",
                line=dict(color="#10b981", width=2, dash="dot"),
                marker=dict(size=6),
            ), secondary_y=True)
            fig.update_layout(**base_layout("Monthly Trends: Applications & Funded Amount", chart_height+40))
            fig.update_yaxes(title_text="Applications", gridcolor=GRID_COLOR, secondary_y=False)
            fig.update_yaxes(title_text="Funded Amount ($)", gridcolor=GRID_COLOR, secondary_y=True)
            st.plotly_chart(fig, use_container_width=True)

    # Term donut
    with col2:
        if "term" in df.columns:
            tm = df["term"].str.strip().value_counts().reset_index()
            tm.columns = ["term","count"]
            fig = go.Figure(go.Pie(
                labels=tm["term"], values=tm["count"], hole=0.55,
                marker=dict(colors=["#3b82f6","#f59e0b"], line=dict(color=CHART_BG, width=2)),
                textfont=dict(color="#e2e8f0"),
            ))
            fig.update_layout(**base_layout("Applications by Term", chart_height+40))
            st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    # Purpose bar
    with col3:
        if "purpose" in df.columns:
            pp = df["purpose"].value_counts().head(10).reset_index()
            pp.columns = ["purpose","count"]
            fig = px.bar(pp, x="count", y="purpose", orientation="h",
                         color="count", color_continuous_scale=["#1e3a5f","#3b82f6","#60a5fa"],
                         text="count")
            fig.update_traces(texttemplate="%{text:,}", textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Top 10 Loan Purposes", chart_height),
                              showlegend=False, coloraxis_showscale=False, yaxis_title="", xaxis_title="")
            st.plotly_chart(fig, use_container_width=True)

    # Employee length
    with col4:
        if "emp_length" in df.columns:
            el = df["emp_length"].value_counts().reset_index()
            el.columns = ["length","count"]
            fig = px.bar(el, x="count", y="length", orientation="h",
                         color="count", color_continuous_scale=["#1a2a4a","#8b5cf6","#a78bfa"],
                         text="count")
            fig.update_traces(texttemplate="%{text:,}", textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Applications by Employment Length", chart_height),
                              showlegend=False, coloraxis_showscale=False, yaxis_title="", xaxis_title="")
            st.plotly_chart(fig, use_container_width=True)

    # Home Ownership treemap
    col5, col6 = st.columns(2)
    with col5:
        if "home_ownership" in df.columns:
            ho = df["home_ownership"].value_counts().reset_index()
            ho.columns = ["ownership","count"]
            fig = px.treemap(ho, path=["ownership"], values="count",
                             color="count", color_continuous_scale=["#0f1a2e","#1e3a5f","#3b82f6"])
            fig.update_layout(**base_layout("Loan Applications by Home Ownership", chart_height),
                              coloraxis_showscale=False)
            fig.update_traces(textfont_size=13, textfont_color="#e2e8f0")
            st.plotly_chart(fig, use_container_width=True)

    # Verification status
    with col6:
        if "verification_status" in df.columns:
            vs = df["verification_status"].value_counts().reset_index()
            vs.columns = ["status","count"]
            fig = px.pie(vs, names="status", values="count",
                         color_discrete_sequence=["#3b82f6","#10b981","#f59e0b"])
            fig.update_layout(**base_layout("Verification Status Split", chart_height))
            fig.update_traces(hole=0.45, textfont=dict(color="#e2e8f0"))
            st.plotly_chart(fig, use_container_width=True)

    # US State choropleth (if state data exists)
    if "address_state" in df.columns:
        st.markdown("<div class='section-header'>GEOGRAPHIC DISTRIBUTION</div>", unsafe_allow_html=True)
        state_grp = df.groupby("address_state").agg(
            apps=("id","count"), funded=("loan_amount","sum")
        ).reset_index()
        fig = px.choropleth(
            state_grp, locations="address_state", locationmode="USA-states",
            color="apps", scope="usa",
            color_continuous_scale=["#0f1a2e","#1e3a5f","#3b82f6","#60a5fa","#bfdbfe"],
            hover_data={"funded": True},
            labels={"apps":"Applications","funded":"Funded Amount"},
        )
        fig.update_layout(**base_layout("Applications by US State", 420),
                          coloraxis_colorbar=dict(title="Apps", tickfont=dict(color=TEXT_COLOR)))
        fig.update_geos(bgcolor=CHART_BG, lakecolor=CHART_BG,
                        landcolor="#111827", subunitcolor=GRID_COLOR)
        st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════════════════
# TAB 3 — TRENDS
# ════════════════════════════════════════════
with tabs[2]:
    col1, col2 = st.columns(2)

    # Monthly funded amount area
    with col1:
        if "issue_month" in df.columns and "loan_amount" in df.columns:
            m_fund = df.groupby("issue_month").agg(funded=("loan_amount","sum")).reset_index()
            m_fund["month"] = m_fund["issue_month"].map(
                {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
                 7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
            )
            fig = go.Figure(go.Scatter(
                x=m_fund["month"], y=m_fund["funded"],
                mode="lines+markers",
                line=dict(color="#06b6d4", width=2.5),
                marker=dict(size=8, color="#06b6d4"),
                fill="tozeroy", fillcolor="rgba(6,182,212,0.1)",
            ))
            fig.update_layout(**base_layout("Monthly Funded Amount", chart_height))
            st.plotly_chart(fig, use_container_width=True)

    # Grade x Good/Bad stacked bar
    with col2:
        if "grade" in df.columns and "good_bad" in df.columns:
            gb_grade = df.groupby(["grade","good_bad"]).size().reset_index(name="count")
            fig = px.bar(gb_grade, x="grade", y="count", color="good_bad",
                         color_discrete_map={"Good":"#10b981","Bad":"#ef4444"},
                         barmode="stack")
            fig.update_layout(**base_layout("Good vs Bad by Grade", chart_height))
            st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    # Avg interest rate by grade
    with col3:
        if "grade" in df.columns and "int_rate_pct" in df.columns:
            rate_grade = df.groupby("grade")["int_rate_pct"].mean().reset_index()
            fig = px.line(rate_grade, x="grade", y="int_rate_pct",
                          markers=True, color_discrete_sequence=["#f59e0b"])
            fig.update_traces(line=dict(width=2.5), marker=dict(size=9))
            fig.update_layout(**base_layout("Avg Interest Rate by Grade", chart_height))
            fig.update_yaxes(ticksuffix="%")
            st.plotly_chart(fig, use_container_width=True)

    # Avg DTI by grade
    with col4:
        if "grade" in df.columns and "dti_pct" in df.columns:
            dti_grade = df.groupby("grade")["dti_pct"].mean().reset_index()
            fig = px.bar(dti_grade, x="grade", y="dti_pct",
                         color="dti_pct", color_continuous_scale=["#1e3a5f","#8b5cf6"],
                         text=dti_grade["dti_pct"].apply(lambda x: f"{x:.1f}%"))
            fig.update_traces(textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Avg DTI by Grade", chart_height),
                              coloraxis_showscale=False)
            fig.update_yaxes(ticksuffix="%")
            st.plotly_chart(fig, use_container_width=True)

    col5, col6 = st.columns(2)

    # Loan amount distribution
    with col5:
        if "loan_amount" in df.columns:
            fig = px.histogram(df, x="loan_amount", nbins=40,
                               color_discrete_sequence=["#3b82f6"],
                               marginal="box")
            fig.update_layout(**base_layout("Loan Amount Distribution", chart_height+40))
            fig.update_traces(marker_line_color=CHART_BG, marker_line_width=0.5)
            st.plotly_chart(fig, use_container_width=True)

    # Annual income distribution
    with col6:
        if "annual_income" in df.columns:
            inc = df[df["annual_income"] < df["annual_income"].quantile(0.99)]
            fig = px.histogram(inc, x="annual_income", nbins=40,
                               color_discrete_sequence=["#10b981"],
                               marginal="box")
            fig.update_layout(**base_layout("Annual Income Distribution", chart_height+40))
            fig.update_traces(marker_line_color=CHART_BG, marker_line_width=0.5)
            st.plotly_chart(fig, use_container_width=True)

    # Installment by purpose box plot
    if "purpose" in df.columns and "installment" in df.columns:
        top_p = df["purpose"].value_counts().head(8).index
        df_p = df[df["purpose"].isin(top_p)]
        fig = px.box(df_p, x="purpose", y="installment",
                     color="purpose", color_discrete_sequence=MULTI_PALETTE)
        fig.update_layout(**base_layout("Installment Distribution by Purpose", chart_height+40),
                          showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════════════════
# TAB 4 — RISK ANALYSIS
# ════════════════════════════════════════════
with tabs[3]:
    col1, col2 = st.columns(2)

    # Bad loan rate by grade
    with col1:
        if "grade" in df.columns and "good_bad" in df.columns:
            risk = df.groupby("grade").apply(
                lambda x: (x["good_bad"]=="Bad").sum() / len(x) * 100
            ).reset_index()
            risk.columns = ["grade","bad_rate"]
            fig = px.bar(risk, x="grade", y="bad_rate",
                         color="bad_rate", color_continuous_scale=["#10b981","#f59e0b","#ef4444"],
                         text=risk["bad_rate"].apply(lambda x: f"{x:.1f}%"))
            fig.update_traces(textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Bad Loan Rate by Grade", chart_height),
                              coloraxis_showscale=False)
            fig.update_yaxes(ticksuffix="%")
            st.plotly_chart(fig, use_container_width=True)

    # Bad loan rate by purpose
    with col2:
        if "purpose" in df.columns and "good_bad" in df.columns:
            risk_p = df.groupby("purpose").apply(
                lambda x: (x["good_bad"]=="Bad").sum() / len(x) * 100 if len(x) > 30 else np.nan
            ).dropna().sort_values(ascending=False).head(10).reset_index()
            risk_p.columns = ["purpose","bad_rate"]
            fig = px.bar(risk_p, x="bad_rate", y="purpose", orientation="h",
                         color="bad_rate", color_continuous_scale=["#10b981","#f59e0b","#ef4444"],
                         text=risk_p["bad_rate"].apply(lambda x: f"{x:.1f}%"))
            fig.update_traces(textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("Bad Loan Rate by Purpose", chart_height),
                              coloraxis_showscale=False, yaxis_title="", xaxis_title="Bad Rate %")
            st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    # DTI distribution: good vs bad
    with col3:
        if "dti_pct" in df.columns and "good_bad" in df.columns:
            fig = px.violin(df, y="dti_pct", x="good_bad", color="good_bad",
                            color_discrete_map={"Good":"#10b981","Bad":"#ef4444"},
                            box=True, points=False)
            fig.update_layout(**base_layout("DTI: Good vs Bad Loans", chart_height))
            fig.update_yaxes(ticksuffix="%")
            st.plotly_chart(fig, use_container_width=True)

    # Interest rate: good vs bad
    with col4:
        if "int_rate_pct" in df.columns and "good_bad" in df.columns:
            fig = px.violin(df, y="int_rate_pct", x="good_bad", color="good_bad",
                            color_discrete_map={"Good":"#10b981","Bad":"#ef4444"},
                            box=True, points=False)
            fig.update_layout(**base_layout("Interest Rate: Good vs Bad Loans", chart_height))
            fig.update_yaxes(ticksuffix="%")
            st.plotly_chart(fig, use_container_width=True)

    # Sub-grade heatmap
    if "sub_grade" in df.columns and "loan_status" in df.columns:
        st.markdown("<div class='section-header'>SUB-GRADE × STATUS HEATMAP</div>", unsafe_allow_html=True)
        pivot = df.pivot_table(index="sub_grade", columns="loan_status",
                               values="id", aggfunc="count", fill_value=0)
        fig = px.imshow(pivot, color_continuous_scale=["#0a0d14","#1e3a5f","#3b82f6"],
                        aspect="auto", text_auto=True)
        fig.update_layout(**base_layout("Sub-Grade × Loan Status Heatmap", chart_height+120),
                          coloraxis_showscale=False)
        fig.update_traces(textfont_size=9, textfont_color="#e2e8f0")
        st.plotly_chart(fig, use_container_width=True)

    # Term x Grade x Bad rate bubble
    if "term" in df.columns and "grade" in df.columns:
        bubble = df.groupby(["grade","term"]).agg(
            count=("id","count"),
            bad_rate=("good_bad", lambda x: (x=="Bad").mean()*100),
            avg_rate=("int_rate_pct","mean"),
        ).reset_index()
        bubble["term"] = bubble["term"].str.strip()
        fig = px.scatter(bubble, x="grade", y="avg_rate", size="count",
                         color="bad_rate", symbol="term",
                         color_continuous_scale=["#10b981","#f59e0b","#ef4444"],
                         hover_data=["count","bad_rate","avg_rate"],
                         size_max=50)
        fig.update_layout(**base_layout("Grade × Rate × Risk Bubble Chart", chart_height+40))
        fig.update_yaxes(ticksuffix="%")
        st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════════════════
# TAB 5 — CORRELATIONS
# ════════════════════════════════════════════
with tabs[4]:
    num_cols = [c for c in ["loan_amount","annual_income","int_rate_pct","dti_pct",
                             "installment","total_payment","total_acc"]
                if c in df.columns]
    if len(num_cols) >= 2:
        col1, col2 = st.columns(2)

        # Correlation heatmap
        with col1:
            corr = df[num_cols].corr()
            fig = px.imshow(corr, text_auto=".2f",
                            color_continuous_scale=["#ef4444","#0a0d14","#10b981"],
                            zmin=-1, zmax=1, aspect="auto")
            fig.update_layout(**base_layout("Feature Correlation Matrix", chart_height+120),
                              coloraxis_showscale=True)
            fig.update_traces(textfont_size=10, textfont_color="#e2e8f0")
            st.plotly_chart(fig, use_container_width=True)

        # Scatter: loan amount vs annual income
        with col2:
            if "loan_amount" in df.columns and "annual_income" in df.columns:
                sample = df.sample(min(3000, len(df)), random_state=42)
                inc_filter = sample["annual_income"] < sample["annual_income"].quantile(0.99)
                sample = sample[inc_filter]
                fig = px.scatter(sample, x="annual_income", y="loan_amount",
                                 color="good_bad" if "good_bad" in sample.columns else None,
                                 color_discrete_map={"Good":"#10b981","Bad":"#ef4444"},
                                 opacity=0.5, size_max=4,
                                 trendline="ols" if "statsmodels" in dir() else None)
                fig.update_layout(**base_layout("Annual Income vs Loan Amount", chart_height+120))
                st.plotly_chart(fig, use_container_width=True)

        col3, col4 = st.columns(2)

        # DTI vs Int Rate scatter
        with col3:
            if "dti_pct" in df.columns and "int_rate_pct" in df.columns:
                sample2 = df.sample(min(3000, len(df)), random_state=99)
                fig = px.scatter(sample2, x="dti_pct", y="int_rate_pct",
                                 color="grade" if "grade" in sample2.columns else None,
                                 color_discrete_sequence=MULTI_PALETTE, opacity=0.6)
                fig.update_layout(**base_layout("DTI vs Interest Rate (by Grade)", chart_height+80))
                fig.update_xaxes(ticksuffix="%")
                fig.update_yaxes(ticksuffix="%")
                st.plotly_chart(fig, use_container_width=True)

        # Pair plot: select 4 numeric
        with col4:
            if "loan_amount" in df.columns and "installment" in df.columns:
                samp3 = df[["loan_amount","installment","int_rate_pct","dti_pct","good_bad"]].dropna().sample(
                    min(2000, len(df)), random_state=7)
                fig = px.scatter_matrix(
                    samp3,
                    dimensions=["loan_amount","installment","int_rate_pct","dti_pct"],
                    color="good_bad",
                    color_discrete_map={"Good":"#10b981","Bad":"#ef4444"},
                    opacity=0.4,
                )
                fig.update_traces(diagonal_visible=False, showupperhalf=False)
                fig.update_layout(**base_layout("Scatter Matrix (sampled 2K)", chart_height+200))
                st.plotly_chart(fig, use_container_width=True)

        # Funded amount by state bar (top 15)
        if "address_state" in df.columns and "loan_amount" in df.columns:
            st.markdown("<div class='section-header'>TOP 15 STATES BY FUNDED AMOUNT</div>", unsafe_allow_html=True)
            top_states = df.groupby("address_state")["loan_amount"].sum().nlargest(15).reset_index()
            fig = px.bar(top_states, x="address_state", y="loan_amount",
                         color="loan_amount", color_continuous_scale=["#1e3a5f","#3b82f6","#60a5fa"],
                         text=top_states["loan_amount"].apply(fmt_m))
            fig.update_traces(textposition="outside", textfont_color="#94a3b8")
            fig.update_layout(**base_layout("", chart_height), coloraxis_showscale=False)
            st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════════════════
# TAB 6 — DETAILS
# ════════════════════════════════════════════
with tabs[5]:
    st.markdown("<div class='section-header'>LOAN RECORDS</div>", unsafe_allow_html=True)

    # Column selector
    display_cols = [c for c in [
        "id","purpose","home_ownership","grade","sub_grade","issue_date",
        "loan_amount","int_rate_pct","dti_pct","installment","total_payment",
        "loan_status","good_bad","address_state","emp_length","annual_income",
        "verification_status","term"
    ] if c in df.columns]

    selected_cols = st.multiselect("Select columns to display", display_cols, default=display_cols[:10])

    # Search
    search = st.text_input("🔍  Search in any column…", placeholder="e.g. debt_consolidation, California…")

    df_show = df[selected_cols].copy() if selected_cols else df.copy()

    if search:
        mask = df_show.astype(str).apply(lambda col: col.str.contains(search, case=False)).any(axis=1)
        df_show = df_show[mask]

    st.info(f"Showing **{len(df_show):,}** records")
    st.dataframe(
        df_show.head(2000),
        use_container_width=True,
        height=500,
    )

    # Download
    csv_bytes = df.to_csv(index=False).encode()
    st.download_button(
        "⬇️  Download Filtered Data as CSV",
        data=csv_bytes,
        file_name="filtered_loan_data.csv",
        mime="text/csv",
    )

    # Summary stats
    st.markdown("<div class='section-header'>DESCRIPTIVE STATISTICS</div>", unsafe_allow_html=True)
    num_only = [c for c in ["loan_amount","annual_income","int_rate_pct","dti_pct","installment","total_payment"] if c in df.columns]
    st.dataframe(df[num_only].describe().T.style.format("{:.2f}"), use_container_width=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("<hr style='border-color:#1e2a3a;margin-top:40px'>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;color:#334155;font-size:0.72rem;font-family:JetBrains Mono,monospace;'>"
    "BANK LOAN ANALYTICS DASHBOARD  •  Powered by Streamlit + Plotly  •  Advanced BI Intelligence"
    "</p>",
    unsafe_allow_html=True
)
