"""
SIE Data & Insights Dashboard
IIT Madras – School of Innovation & Entrepreneurship
Author : Vishnu Prasanth G K
Data   : CSV files in /data folder (no database needed)
Run    : streamlit run app.py
"""

import streamlit as st
import pandas as pd
import os
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="SIE Insights | IIT Madras",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  BRAND COLOURS  (IIT Madras)
# ─────────────────────────────────────────────
NAVY  = "#003366"
GOLD  = "#C8A951"
WHITE = "#FFFFFF"
LGRAY = "#F4F6FA"
TEAL  = "#0A7B8A"
RED   = "#C0392B"
GREEN = "#1A7A4A"

# ─────────────────────────────────────────────
#  CSS
# ─────────────────────────────────────────────
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;700&family=DM+Sans:wght@300;400;600&display=swap');

html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
    background-color: {LGRAY};
}}
section[data-testid="stSidebar"] {{
    background: {NAVY} !important;
    border-right: 3px solid {GOLD};
}}
section[data-testid="stSidebar"] * {{ color: {WHITE} !important; }}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stMultiSelect label {{
    color: {GOLD} !important; font-weight: 600;
}}
div[data-testid="metric-container"] {{
    background: {WHITE};
    border-left: 5px solid {GOLD};
    border-radius: 8px;
    padding: 16px 20px;
    box-shadow: 0 2px 12px rgba(0,51,102,0.08);
}}
div[data-testid="metric-container"] label {{
    color: {NAVY} !important; font-weight: 600;
    font-size: 0.78rem; letter-spacing: 0.05em; text-transform: uppercase;
}}
div[data-testid="metric-container"] [data-testid="stMetricValue"] {{
    color: {NAVY} !important;
    font-family: 'EB Garamond', serif;
    font-size: 2rem !important;
}}
.section-header {{
    font-family: 'EB Garamond', serif;
    color: {NAVY}; font-size: 1.5rem; font-weight: 700;
    border-bottom: 2px solid {GOLD};
    padding-bottom: 6px; margin: 28px 0 18px 0;
}}
.top-banner {{
    background: linear-gradient(135deg, {NAVY} 0%, #005599 100%);
    border-radius: 12px; padding: 28px 36px; margin-bottom: 28px;
    box-shadow: 0 4px 20px rgba(0,51,102,0.25);
}}
.banner-title {{
    font-family: 'EB Garamond', serif; color: {WHITE};
    font-size: 2rem; font-weight: 700; margin: 0; line-height: 1.2;
}}
.banner-sub {{ color: {GOLD}; font-size: 0.95rem; font-weight: 600;
    letter-spacing: 0.08em; text-transform: uppercase; margin-top: 4px; }}
.banner-badge {{
    background: {GOLD}; color: {NAVY}; font-weight: 700;
    padding: 8px 18px; border-radius: 20px;
    font-size: 0.85rem; letter-spacing: 0.04em; display: inline-block;
}}
.stTabs [data-baseweb="tab-list"] {{
    background-color: {WHITE}; border-radius: 10px 10px 0 0;
    border-bottom: 2px solid {GOLD};
}}
.stTabs [data-baseweb="tab"] {{
    color: {NAVY}; font-weight: 600; font-size: 0.88rem; padding: 12px 22px;
}}
.stTabs [aria-selected="true"] {{
    background-color: {NAVY} !important;
    color: {WHITE} !important; border-radius: 8px 8px 0 0;
}}
.insight-box {{
    background: linear-gradient(135deg,#EAF4FF,#F0F9FF);
    border-left: 4px solid {NAVY}; border-radius: 6px;
    padding: 14px 18px; margin: 14px 0; font-size: 0.9rem; color: #2C2C3E;
}}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  LOAD DATA  (CSV → DataFrame)
# ─────────────────────────────────────────────
@st.cache_data
def load_all():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    dfs  = {}
    for name in ["teams","startups","events","funding","mentors","mous","kpi_monthly"]:
        dfs[name] = pd.read_csv(os.path.join(base, f"{name}.csv"))

    dfs["teams"]["formed_date"]    = pd.to_datetime(dfs["teams"]["formed_date"])
    dfs["events"]["event_date"]    = pd.to_datetime(dfs["events"]["event_date"])
    dfs["mous"]["expiry_date"]     = pd.to_datetime(dfs["mous"]["expiry_date"])
    dfs["kpi_monthly"]["month_dt"] = pd.to_datetime(dfs["kpi_monthly"]["month"])
    return dfs

D = load_all()

# ─────────────────────────────────────────────
#  SIDEBAR FILTERS
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"### 🎓 SIE Dashboard")
    st.markdown("**IIT Madras**")
    st.markdown("---")

    prog_filter = st.multiselect(
        "Program",
        ["CFI","Nirmaan","Both"],
        default=["CFI","Nirmaan","Both"],
    )
    year_filter = st.multiselect(
        "Year",
        [2022, 2023, 2024, 2025],
        default=[2022, 2023, 2024, 2025],
    )
    st.markdown("---")
    st.markdown(f"""
    <div style='font-size:0.75rem;color:#aac4e8;line-height:2;'>
    <b style='color:{GOLD}'>Period</b><br>Jan 2022 – Dec 2025<br>
    <b style='color:{GOLD}'>Programs</b><br>CFI · Nirmaan · Outreach · MoUs<br>
    <b style='color:{GOLD}'>Built by</b><br>Vishnu Prasanth G K
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  APPLY FILTERS
# ─────────────────────────────────────────────
teams_f    = D["teams"][
    D["teams"]["program"].isin(prog_filter) &
    D["teams"]["formed_date"].dt.year.isin(year_filter)
]
startups_f = D["startups"][D["startups"]["program_origin"].isin(prog_filter)]
events_f   = D["events"][D["events"]["event_date"].dt.year.isin(year_filter)]
funding_f  = D["funding"][D["funding"]["year"].isin(year_filter)]
kpi_f      = D["kpi_monthly"][
    D["kpi_monthly"]["program"].isin(prog_filter) &
    D["kpi_monthly"]["month_dt"].dt.year.isin(year_filter)
]

# ─────────────────────────────────────────────
#  BANNER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="top-banner">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px;">
    <div>
      <p class="banner-sub">IIT Madras · School of Innovation &amp; Entrepreneurship</p>
      <p class="banner-title">Data &amp; Insights Dashboard</p>
      <p style="color:#aac4e8;margin:6px 0 0 0;font-size:0.88rem;">
        KPI tracking · Impact reporting · CSR readiness · Program intelligence
      </p>
    </div>
    <div style="text-align:right;">
      <span class="banner-badge">SIE Analytics Hub</span>
      <p style="color:{GOLD};font-size:0.8rem;margin-top:10px;">
        CFI · Nirmaan · Outreach · MoUs
      </p>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TOP KPI STRIP
# ─────────────────────────────────────────────
st.markdown('<p class="section-header">Executive KPI Summary</p>', unsafe_allow_html=True)
k1,k2,k3,k4,k5,k6 = st.columns(6)
k1.metric("Active Teams",     int(teams_f["is_active"].sum()))
k2.metric("Startups",         len(startups_f))
k3.metric("Funding Raised",   f"₹{startups_f['total_raised_inr'].sum()/1e7:.1f} Cr")
k4.metric("Jobs Created",     int(startups_f["employees"].sum()))
k5.metric("Events Held",      len(events_f))
k6.metric("Active MoUs",      int(D["mous"]["is_active"].sum()))

# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────
tabs = st.tabs([
    "📊 Program Overview",
    "🚀 Startup Impact",
    "💰 CSR & Funding",
    "🎯 Events & Outreach",
    "🤝 Mentorship & MoUs",
    "📈 KPI Trends",
])

# ════════════════════════════════════════════
# TAB 1 — PROGRAM OVERVIEW
# ════════════════════════════════════════════
with tabs[0]:
    st.markdown('<p class="section-header">Program Pipeline — CFI & Nirmaan</p>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        stage_order = ["Idea","Prototype","MVP","Scaling","Graduated"]
        sd = teams_f.groupby(["program","stage"]).size().reset_index(name="count")
        sd["stage"] = pd.Categorical(sd["stage"], categories=stage_order, ordered=True)
        fig = px.bar(sd.sort_values("stage"), x="stage", y="count", color="program",
                     barmode="group", title="Teams by Innovation Stage",
                     color_discrete_map={"CFI":NAVY,"Nirmaan":GOLD,"Both":TEAL})
        fig.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                          font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        dd = teams_f.groupby("domain").size().reset_index(name="count").sort_values("count")
        fig2 = px.bar(dd, x="count", y="domain", orientation="h",
                      title="Teams by Technology Domain",
                      color="count",
                      color_continuous_scale=[[0,"#D4E8FF"],[1,NAVY]])
        fig2.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY,
                           coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        pp = teams_f["program"].value_counts().reset_index()
        pp.columns = ["program","count"]
        fig3 = px.pie(pp, names="program", values="count",
                      title="Team Distribution by Program",
                      color_discrete_sequence=[NAVY, GOLD, TEAL])
        fig3.update_traces(textposition="inside", textinfo="percent+label")
        fig3.update_layout(paper_bgcolor=WHITE, font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        cc = (teams_f.groupby("college").size()
              .reset_index(name="count")
              .sort_values("count", ascending=False).head(7))
        fig4 = px.bar(cc, x="college", y="count", title="Teams by College (Top 7)",
                      color_discrete_sequence=[NAVY], text="count")
        fig4.update_traces(textposition="outside")
        fig4.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY,
                           xaxis_tickangle=-25)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<div class="insight-box">💡 <b>Insight:</b> Prototype and MVP stages dominate the pipeline, indicating a healthy mid-funnel. Targeted scaling support could accelerate the graduation rate significantly.</div>',
                unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 2 — STARTUP IMPACT
# ════════════════════════════════════════════
with tabs[1]:
    st.markdown('<p class="section-header">Startup Ecosystem Impact</p>', unsafe_allow_html=True)

    s1,s2,s3,s4 = st.columns(4)
    s1.metric("Active Startups",   len(startups_f[startups_f["status"]=="Active"]))
    s2.metric("Total Jobs",        int(startups_f["employees"].sum()))
    s3.metric("Patents Filed",     int(startups_f["patents_filed"].sum()))
    s4.metric("Products Launched", int(startups_f["products_launched"].sum()))

    c1, c2 = st.columns(2)
    with c1:
        fsd = (startups_f.groupby("funding_stage")
               .agg(count=("startup_id","count"), total=("total_raised_inr","sum"))
               .reset_index())
        fsd["raised_cr"] = fsd["total"] / 1e7
        fig = px.bar(fsd, x="funding_stage", y="count",
                     color="raised_cr", text="count",
                     title="Startups by Funding Stage",
                     color_continuous_scale=[[0,"#D4E8FF"],[1,NAVY]],
                     labels={"raised_cr":"₹ Cr Raised"})
        fig.update_traces(textposition="outside")
        fig.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                          font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        dr = (startups_f.groupby("domain")
              .agg(startups=("startup_id","count"),
                   raised=("total_raised_inr","sum"),
                   jobs=("employees","sum"))
              .reset_index())
        dr["raised_cr"] = dr["raised"] / 1e7
        fig2 = px.scatter(dr, x="startups", y="raised_cr", size="jobs",
                          color="domain", title="Domain: Startups vs Funding (bubble = Jobs)",
                          labels={"startups":"# Startups","raised_cr":"Funding (₹ Cr)"},
                          color_discrete_sequence=px.colors.qualitative.Bold)
        fig2.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st_status = startups_f["status"].value_counts().reset_index()
        st_status.columns = ["status","count"]
        fig3 = px.pie(st_status, names="status", values="count",
                      title="Startup Status Distribution",
                      color="status",
                      color_discrete_map={"Active":GREEN,"Exited":GOLD,"Pivoted":TEAL,"Shutdown":RED})
        fig3.update_traces(textposition="inside", textinfo="percent+label")
        fig3.update_layout(paper_bgcolor=WHITE, font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        yr = (startups_f.groupby("founded_year")
              .agg(count=("startup_id","count"), jobs=("employees","sum"))
              .reset_index())
        fig4 = make_subplots(specs=[[{"secondary_y":True}]])
        fig4.add_trace(go.Bar(x=yr["founded_year"], y=yr["count"],
                              name="Startups", marker_color=NAVY), secondary_y=False)
        fig4.add_trace(go.Scatter(x=yr["founded_year"], y=yr["jobs"],
                                  name="Jobs", line=dict(color=GOLD, width=3),
                                  mode="lines+markers"), secondary_y=True)
        fig4.update_layout(title_text="Startups & Jobs by Founding Year",
                           plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<p class="section-header">Startup Directory</p>', unsafe_allow_html=True)
    show = startups_f[["startup_name","domain","funding_stage","total_raised_inr",
                        "employees","status","patents_filed","products_launched"]].copy()
    show["total_raised_inr"] = show["total_raised_inr"].apply(lambda x: f"₹{x/1e5:.1f}L")
    show.columns = ["Startup","Domain","Funding Stage","Raised","Employees",
                    "Status","Patents","Products"]
    st.dataframe(show, use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 3 — CSR & FUNDING
# ════════════════════════════════════════════
with tabs[2]:
    st.markdown('<p class="section-header">CSR & Fundraising Intelligence</p>', unsafe_allow_html=True)

    f1,f2,f3,f4 = st.columns(4)
    f1.metric("Total Grants",    len(funding_f))
    f2.metric("Total Received",  f"₹{funding_f['amount_inr'].sum()/1e7:.1f} Cr")
    f3.metric("Total Utilized",  f"₹{funding_f['utilized_inr'].sum()/1e7:.1f} Cr")
    f4.metric("Avg Utilization", f"{funding_f['utilization_pct'].mean():.1f}%")

    c1, c2 = st.columns(2)
    with c1:
        pf = (funding_f.groupby("program")
              .agg(received=("amount_inr","sum"), utilized=("utilized_inr","sum"))
              .reset_index())
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Received", x=pf["program"],
                             y=pf["received"]/1e7, marker_color=NAVY))
        fig.add_trace(go.Bar(name="Utilized", x=pf["program"],
                             y=pf["utilized"]/1e7, marker_color=GOLD))
        fig.update_layout(barmode="group", title="CSR Funding by Program (₹ Cr)",
                          plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                          font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        don = (funding_f.groupby("donor_org")["amount_inr"].sum()
               .reset_index().sort_values("amount_inr").tail(10))
        don["cr"] = don["amount_inr"] / 1e7
        fig2 = px.bar(don, x="cr", y="donor_org", orientation="h",
                      title="Top 10 Donors (₹ Cr)",
                      color="cr", color_continuous_scale=[[0,"#D4E8FF"],[1,NAVY]])
        fig2.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY,
                           coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        pur = funding_f.groupby("purpose")["amount_inr"].sum().reset_index()
        pur["cr"] = pur["amount_inr"] / 1e7
        fig3 = px.pie(pur, names="purpose", values="cr",
                      title="Funding Allocation by Purpose (₹ Cr)",
                      color_discrete_sequence=[NAVY,GOLD,TEAL,GREEN,RED,"#7F3FBF","#E67E22"])
        fig3.update_traces(textposition="inside", textinfo="percent+label")
        fig3.update_layout(paper_bgcolor=WHITE, font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        yrf = funding_f.groupby("year")["amount_inr"].sum().reset_index()
        yrf["cr"] = yrf["amount_inr"] / 1e7
        fig4 = px.line(yrf, x="year", y="cr", markers=True,
                       title="Annual CSR Inflow (₹ Cr)",
                       color_discrete_sequence=[NAVY])
        fig4.update_traces(line_width=3, marker_size=10, marker_color=GOLD)
        fig4.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<p class="section-header">⚠️ Grants Pending Action</p>', unsafe_allow_html=True)
    pending = funding_f[funding_f["status"].isin(["Pending","Received"])][
        ["funding_id","donor_org","program","amount_inr","utilization_pct","status","reporting_due"]
    ].copy()
    pending["amount_inr"] = pending["amount_inr"].apply(lambda x: f"₹{x/1e5:.1f}L")
    pending.columns = ["Grant ID","Donor","Program","Amount","Util %","Status","Due Date"]
    st.dataframe(pending, use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 4 — EVENTS
# ════════════════════════════════════════════
with tabs[3]:
    st.markdown('<p class="section-header">Events & Outreach Analytics</p>', unsafe_allow_html=True)

    e1,e2,e3,e4 = st.columns(4)
    e1.metric("Events Held",        len(events_f))
    e2.metric("Total Registrations",f"{int(events_f['registrations'].sum()):,}")
    e3.metric("Total Attendees",    f"{int(events_f['attendance'].sum()):,}")
    e4.metric("Avg Satisfaction",   f"{events_f['satisfaction_score'].mean():.2f}/5")

    c1, c2 = st.columns(2)
    with c1:
        et = (events_f.groupby("event_type")
              .agg(count=("event_id","count"),
                   avg_att=("attendance","mean"),
                   avg_sat=("satisfaction_score","mean"))
              .reset_index())
        fig = px.scatter(et, x="avg_att", y="avg_sat", size="count",
                         text="event_type", color="event_type",
                         title="Event Type: Attendance vs Satisfaction",
                         color_discrete_sequence=px.colors.qualitative.Bold)
        fig.update_traces(textposition="top center")
        fig.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                          font_family="DM Sans", title_font_color=NAVY, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        md = (events_f.groupby("online_offline")
              .agg(events=("event_id","count"), avg_att=("attendance","mean"))
              .reset_index())
        fig2 = px.bar(md, x="online_offline", y="avg_att",
                      color="online_offline", text="events",
                      title="Average Attendance by Event Mode",
                      color_discrete_map={"Online":TEAL,"Offline":NAVY,"Hybrid":GOLD})
        fig2.update_traces(texttemplate="%{text} events", textposition="outside")
        fig2.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY, showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        events_f2 = events_f.copy()
        events_f2["quarter"] = events_f2["event_date"].dt.to_period("Q").astype(str)
        qd = (events_f2.groupby("quarter")
              .agg(count=("event_id","count"), participants=("attendance","sum"))
              .reset_index().sort_values("quarter"))
        fig3 = make_subplots(specs=[[{"secondary_y":True}]])
        fig3.add_trace(go.Bar(x=qd["quarter"], y=qd["count"],
                              name="Events", marker_color=NAVY), secondary_y=False)
        fig3.add_trace(go.Scatter(x=qd["quarter"], y=qd["participants"],
                                  name="Participants",
                                  line=dict(color=GOLD, width=2.5), mode="lines+markers"),
                       secondary_y=True)
        fig3.update_layout(title_text="Quarterly Events & Participants",
                           plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        fig4 = px.histogram(events_f, x="satisfaction_score", nbins=15,
                            title="Satisfaction Score Distribution",
                            color_discrete_sequence=[NAVY])
        fig4.add_vline(x=events_f["satisfaction_score"].mean(),
                       line_dash="dash", line_color=GOLD,
                       annotation_text=f"Mean: {events_f['satisfaction_score'].mean():.2f}")
        fig4.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<div class="insight-box">💡 <b>Insight:</b> Hackathons and Demo Days consistently score highest on satisfaction. Hybrid events attract the broadest audience — recommend scaling hybrid formats for 2025 outreach.</div>',
                unsafe_allow_html=True)

# ════════════════════════════════════════════
# TAB 5 — MENTORSHIP & MoUs
# ════════════════════════════════════════════
with tabs[4]:
    st.markdown('<p class="section-header">Mentorship Ecosystem</p>', unsafe_allow_html=True)

    men = D["mentors"]
    m1,m2,m3,m4 = st.columns(4)
    m1.metric("Total Mentors",   len(men))
    m2.metric("Total Sessions",  int(men["sessions_conducted"].sum()))
    m3.metric("Avg Rating",      f"{men['rating'].mean():.2f}/5")
    m4.metric("Teams Mentored",  int(men["teams_mentored"].sum()))

    c1, c2 = st.columns(2)
    with c1:
        mt = (men.groupby("mentor_type")
              .agg(count=("mentor_id","count"),
                   avg_rating=("rating","mean"),
                   sessions=("sessions_conducted","sum"))
              .reset_index())
        fig = px.bar(mt, x="mentor_type", y="count", color="avg_rating",
                     text="count", title="Mentors by Type & Avg Rating",
                     color_continuous_scale=[[0,"#D4E8FF"],[1,NAVY]])
        fig.update_traces(textposition="outside")
        fig.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                          font_family="DM Sans", title_font_color=NAVY, xaxis_tickangle=-15)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        top_m = men.sort_values("teams_mentored", ascending=False).head(10)
        fig2 = px.bar(top_m, x="teams_mentored", y="mentor_name", orientation="h",
                      color="rating", title="Top 10 Mentors by Teams Mentored",
                      color_continuous_scale=[[0,LGRAY],[1,NAVY]])
        fig2.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY,
                           yaxis=dict(categoryorder="total ascending"))
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<p class="section-header">MoU Portfolio Health</p>', unsafe_allow_html=True)

    mous = D["mous"].copy()
    mous["delivery_pct"] = (mous["deliverables_met"] / mous["total_deliverables"] * 100).round(1)
    expiring = mous[(mous["is_active"]==1) &
                    (mous["expiry_date"] < pd.Timestamp.now() + pd.Timedelta(days=90))]

    mo1,mo2,mo3,mo4 = st.columns(4)
    mo1.metric("Total MoUs",     len(mous))
    mo2.metric("Active",         int(mous["is_active"].sum()))
    mo3.metric("Expiring 90 days", len(expiring), delta=f"-{len(expiring)} at risk",
               delta_color="inverse")
    mo4.metric("Avg Delivery",   f"{mous['delivery_pct'].mean():.1f}%")

    c3, c4 = st.columns(2)
    with c3:
        mt2 = (mous.groupby("partner_type")
               .agg(total=("mou_id","count"), active=("is_active","sum"))
               .reset_index())
        mt2["expired"] = mt2["total"] - mt2["active"]
        fig3 = go.Figure()
        fig3.add_trace(go.Bar(name="Active",  x=mt2["partner_type"], y=mt2["active"],  marker_color=GREEN))
        fig3.add_trace(go.Bar(name="Expired", x=mt2["partner_type"], y=mt2["expired"], marker_color=RED))
        fig3.update_layout(barmode="stack", title="MoU Status by Partner Type",
                           plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY, xaxis_tickangle=-15)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        active_mous = mous[mous["is_active"]==1]
        fig4 = px.scatter(active_mous, x="validity_months", y="delivery_pct",
                          color="partner_type", size="total_deliverables",
                          title="Active MoUs: Validity vs Delivery %",
                          labels={"validity_months":"Validity (months)",
                                  "delivery_pct":"Delivery %"},
                          color_discrete_sequence=px.colors.qualitative.Bold)
        fig4.add_hline(y=50, line_dash="dash", line_color=RED,
                       annotation_text="Risk Threshold (50%)")
        fig4.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig4, use_container_width=True)

    if len(expiring) > 0:
        st.warning(f"⚠️  {len(expiring)} MoU(s) expiring within 90 days — action required")
        disp = expiring[["mou_id","partner_name","partner_type","program",
                          "expiry_date","delivery_pct"]].copy()
        disp.columns = ["MoU ID","Partner","Type","Program","Expiry","Delivery %"]
        st.dataframe(disp, use_container_width=True, hide_index=True)

# ════════════════════════════════════════════
# TAB 6 — KPI TRENDS
# ════════════════════════════════════════════
with tabs[5]:
    st.markdown('<p class="section-header">Monthly KPI Trends</p>', unsafe_allow_html=True)

    kpi = kpi_f.sort_values("month_dt")

    c1, c2 = st.columns(2)
    with c1:
        fig = px.line(kpi, x="month_dt", y="active_teams", color="program",
                      title="Active Teams Over Time",
                      color_discrete_map={"CFI":NAVY,"Nirmaan":GOLD})
        fig.update_traces(line_width=2.5)
        fig.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                          font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig2 = px.line(kpi, x="month_dt", y="mentorship_sessions", color="program",
                       title="Monthly Mentorship Sessions",
                       color_discrete_map={"CFI":NAVY,"Nirmaan":GOLD})
        fig2.update_traces(line_width=2.5)
        fig2.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        tot = (kpi.groupby("month_dt")
               .agg(funding=("funding_received_inr","sum"), new_teams=("new_teams","sum"))
               .reset_index())
        tot["funding_lakhs"] = tot["funding"] / 1e5
        fig3 = make_subplots(specs=[[{"secondary_y":True}]])
        fig3.add_trace(go.Bar(x=tot["month_dt"], y=tot["funding_lakhs"],
                              name="Funding (₹L)", marker_color=GOLD, opacity=0.75),
                       secondary_y=False)
        fig3.add_trace(go.Scatter(x=tot["month_dt"], y=tot["new_teams"],
                                  name="New Teams",
                                  line=dict(color=NAVY, width=2.5), mode="lines+markers"),
                       secondary_y=True)
        fig3.update_layout(title_text="Monthly Funding Inflow & New Teams",
                           plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        soc = kpi.groupby("month_dt")["social_media_reach"].sum().reset_index()
        fig4 = px.area(soc, x="month_dt", y="social_media_reach",
                       title="Combined Social Media Reach",
                       color_discrete_sequence=[NAVY])
        fig4.update_traces(fillcolor="rgba(0,51,102,0.12)")
        fig4.update_layout(plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                           font_family="DM Sans", title_font_color=NAVY)
        st.plotly_chart(fig4, use_container_width=True)

    st.markdown('<p class="section-header">Startup Graduation Trend (3-Month Rolling Avg)</p>',
                unsafe_allow_html=True)
    grad = kpi.groupby("month_dt")["startups_graduated"].sum().reset_index()
    grad["rolling_3m"] = grad["startups_graduated"].rolling(3).mean()
    fig5 = go.Figure()
    fig5.add_trace(go.Bar(x=grad["month_dt"], y=grad["startups_graduated"],
                          name="Graduated", marker_color=f"rgba(0,51,102,0.45)"))
    fig5.add_trace(go.Scatter(x=grad["month_dt"], y=grad["rolling_3m"],
                              name="3M Rolling Avg",
                              line=dict(color=GOLD, width=3), mode="lines"))
    fig5.update_layout(title="Monthly Startup Graduations",
                       plot_bgcolor=WHITE, paper_bgcolor=WHITE,
                       font_family="DM Sans", title_font_color=NAVY)
    st.plotly_chart(fig5, use_container_width=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#888;font-size:0.8rem;padding:8px;'>"
    "SIE Insights Dashboard · IIT Madras · School of Innovation &amp; Entrepreneurship · "
    "Built by <b>Vishnu Prasanth G K</b> · Synthetic data · 2022–2025"
    "</div>",
    unsafe_allow_html=True,
)
