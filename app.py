from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ============================================================
# UBER RIDE ANALYTICS DASHBOARD
# Built for the supplied Uber_Drive.csv dataset.
# Note: this dataset has no fare/revenue/customer-ID columns.
# ============================================================

st.set_page_config(
    page_title="Uber Ride Analytics",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------- DESIGN SYSTEM ----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

:root { color-scheme: dark; }
.stApp {
    background: radial-gradient(ellipse at 15% 0%, #111e31 0%, #080d16 42%, #070b13 100%);
    color: #e7edf6;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: rgba(7,11,19,.88); }
.block-container { max-width: 1600px; padding: 1.0rem 1.35rem 2.2rem; }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0c1421 0%, #0a111c 100%);
    border-right: 1px solid rgba(134,157,187,.15);
}
[data-testid="stSidebar"] > div { padding-top: 1rem; }
[data-testid="stSidebar"] * { color: #c8d3e1; }
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 7px 10px; border-radius: 8px; font-size: 13px;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: #17263a; }
h1,h2,h3 { font-family: 'Space Grotesk', sans-serif !important; }
div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#131f30,#101a29);
    border: 1px solid rgba(142,163,190,.16);
    border-radius: 10px; padding: 14px 15px;
    min-height: 112px; box-shadow: 0 8px 22px rgba(0,0,0,.14);
}
div[data-testid="stMetricLabel"] { color: #9eafc4 !important; font-size: 12px; }
div[data-testid="stMetricValue"] { color: #f3f6fb !important; font-family: 'Space Grotesk'; }
div[data-testid="stMetricDelta"] { font-size: 11px; }
.panel-title {
    color: #eef4fb; font: 600 15px 'Space Grotesk';
    padding: 2px 0 10px;
}
.small-muted { color: #8597ad; font-size: 11px; }
.brand {
    font: 700 17px 'Space Grotesk'; color: #f4f7fb;
    padding: 5px 0 18px; letter-spacing: .2px;
}
.brand span { color: #f28b35; }
.topline {
    display:flex; align-items:center; justify-content:space-between;
    padding: 7px 2px 17px; border-bottom: 1px solid rgba(134,157,187,.12);
    margin-bottom: 17px;
}
.top-title { font: 600 17px 'Space Grotesk'; color:#eaf0f8; }
.top-sub { color:#8294aa; font-size:11px; margin-top:2px; }
.tag {
    display:inline-block; border:1px solid rgba(242,139,53,.35);
    color:#f6a45f; background:rgba(242,139,53,.09);
    padding:5px 9px; border-radius:6px; font-size:10px; font-weight:700;
    letter-spacing:.5px;
}
.insight-card {
    background: linear-gradient(145deg,#172437,#111b2a);
    border:1px solid rgba(242,139,53,.24); border-radius:10px;
    padding:14px; margin-bottom:10px;
}
.insight-title { font:600 14px 'Space Grotesk'; color:#f3f6fb; margin:5px 0 8px; }
.insight-text { color:#9eafc4; font-size:11px; line-height:1.55; }
.insight-stat { color:#f4a15b; font:700 20px 'Space Grotesk'; }
hr { border-color: rgba(134,157,187,.14) !important; }
.stTabs [data-baseweb="tab-list"] { gap:7px; }
.stTabs [data-baseweb="tab"] { background:#111d2c; border-radius:7px 7px 0 0; }
.stTabs [aria-selected="true"] { background:#20334b !important; }
.stButton button,.stDownloadButton button {
    border-radius:7px; background:#d8752e; color:#fff; border:0; font-weight:700;
}
[data-testid="stDataFrame"] { border:1px solid rgba(134,157,187,.15); border-radius:8px; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

# ---------------------------- CHART STYLE ----------------------------
ORANGE = "#f28b35"
BLUE = "#4d9de0"
TEAL = "#36b7a0"
PURPLE = "#a78bfa"
MUTED = "#91a2b8"

def chart_style(fig, height=300):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#dbe5f1", size=10),
        title=dict(font=dict(family="Space Grotesk", size=14, color="#eef4fb")),
        margin=dict(l=12, r=12, t=48, b=22),
        height=height,
        legend=dict(orientation="h", y=1.12, x=0, bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#17263a", font_color="#fff"),
    )
    fig.update_xaxes(gridcolor="rgba(145,162,184,.12)", zerolinecolor="rgba(145,162,184,.12)")
    fig.update_yaxes(gridcolor="rgba(145,162,184,.12)", zerolinecolor="rgba(145,162,184,.12)")
    return fig

def panel_heading(title, note=None):
    st.markdown(f'<div class="panel-title">{title}</div>', unsafe_allow_html=True)
    if note:
        st.markdown(f'<div class="small-muted" style="margin-top:-8px;margin-bottom:8px">{note}</div>', unsafe_allow_html=True)

# ---------------------------- DATA ----------------------------
@st.cache_data(show_spinner="Preparing Uber ride data...")
def load_data(file):
    if file is not None:
        original = pd.read_csv(file)
    else:
        options = [
            Path("Dataset/Uber_Drive.csv"),
            Path("Uber_Drive.csv"),
            Path("data/Uber_Drive.csv"),
        ]
        path = next((p for p in options if p.exists()), None)
        if path is None:
            return None, None
        original = pd.read_csv(path)

    required = ["START_DATE*", "END_DATE*", "CATEGORY*", "START*", "STOP*", "MILES*", "PURPOSE*"]
    missing = [c for c in required if c not in original.columns]
    if missing:
        raise ValueError("Missing expected dataset columns: " + ", ".join(missing))

    df = original.copy()
    # Remove duplicate records
    df = df.drop_duplicates().copy()
    df["START_DATE*"] = pd.to_datetime(df["START_DATE*"], errors="coerce", format="mixed")
    df["END_DATE*"] = pd.to_datetime(df["END_DATE*"], errors="coerce", format="mixed")
    df["MILES*"] = pd.to_numeric(df["MILES*"], errors="coerce")
    # Remove invalid negative distance records
    df = df[df["MILES*"] >= 0].copy()
    df["OUTLIER_FLAG"] = df["MILES*"] >= 9999
    df = df[~df["OUTLIER_FLAG"]].copy()
    for col in ["CATEGORY*", "START*", "STOP*", "PURPOSE*"]:
        df[col] = df[col].astype("string").str.strip().replace({"": pd.NA, "nan": pd.NA})
    df["CATEGORY*"] = df["CATEGORY*"].fillna("Unknown")
    df["PURPOSE*"] = df["PURPOSE*"].fillna("Unspecified")
    df = df.dropna(subset=["START_DATE*", "MILES*"]).copy()
    df["HOUR"] = df["START_DATE*"].dt.hour
    df["DAY"] = df["START_DATE*"].dt.day_name()
    df["MONTH"] = df["START_DATE*"].dt.to_period("M").astype(str)
    df["DATE"] = df["START_DATE*"].dt.date
    df["DURATION_MIN"] = (df["END_DATE*"] - df["START_DATE*"]).dt.total_seconds() / 60
    df["PERIOD"] = np.select(
        [df["HOUR"].between(5,11), df["HOUR"].between(12,16),
         df["HOUR"].between(17,20)],
        ["Morning","Afternoon","Evening"], default="Night"
    )
    df["ROUTE"] = df["START*"].fillna("Unknown").astype(str) + " → " + df["STOP*"].fillna("Unknown").astype(str)
    return original, df

# ---------------------------- SIDEBAR ----------------------------
st.sidebar.markdown(
    '<div class="brand">◈ <span>UBER</span> RIDE ANALYTICS</div>',
    unsafe_allow_html=True
)
st.sidebar.caption("RIDE INTELLIGENCE PLATFORM")
st.sidebar.markdown("---")
uploaded = st.sidebar.file_uploader("DATA SOURCE · Upload CSV", type=["csv"])
try:
    original, df = load_data(uploaded)
except Exception as error:
    st.error(f"Dataset error: {error}")
    st.stop()

if df is None:
    st.markdown('<div class="topline"><div><div class="top-title">Uber Executive Overview</div><div class="top-sub">Mobility intelligence workspace</div></div><span class="tag">DATA REQUIRED</span></div>', unsafe_allow_html=True)
    st.warning("Could not find the CSV automatically. Upload Uber_Drive.csv in the sidebar, or place it in Dataset/Uber_Drive.csv.")
    st.stop()

st.sidebar.markdown("### ANALYTICS NAVIGATION")
page = st.sidebar.radio(
    "Navigate",
    ["Executive Overview", "Ride Patterns", "Time Intelligence", "Locations & Routes", "Data Quality", "Data Explorer"],
    label_visibility="collapsed",
)
st.sidebar.markdown("---")
st.sidebar.markdown("### FILTERS")
valid_dates = df["START_DATE*"].dropna()
date_range = st.sidebar.date_input(
    "Date range",
    value=(valid_dates.min().date(), valid_dates.max().date()),
    min_value=valid_dates.min().date(),
    max_value=valid_dates.max().date(),
)
categories = sorted(df["CATEGORY*"].unique().tolist())
chosen_categories = st.sidebar.multiselect("Ride category", categories, default=categories)
purposes = sorted(df["PURPOSE*"].unique().tolist())
chosen_purposes = st.sidebar.multiselect("Ride purpose", purposes, default=purposes)
st.sidebar.markdown("---")
st.sidebar.caption(f"Source records · {len(original):,}")
st.sidebar.caption("Uber Ride History Dataset")

# ---------------------------- FILTERS ----------------------------
view = df.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    view = view[
        view["START_DATE*"].dt.date.between(
            date_range[0], date_range[1]
        )
    ]
elif date_range:
    view = view[
        view["START_DATE*"].dt.date == date_range
    ]
view = view[view["CATEGORY*"].isin(chosen_categories)]
view = view[view["PURPOSE*"].isin(chosen_purposes)]
if view.empty:
    st.warning("No data matches the current filters. Change the filters in the sidebar.")
    st.stop()

# ---------------------------- TOP BAR ----------------------------
st.markdown(
    f'<div class="topline"><div><div class="top-title">{page}</div>'
    f'<div class="top-sub">Uber Ride Intelligence &nbsp; / &nbsp; Data Science Workspace</div></div>'
    f'<span class="tag">● LIVE DATA VIEW</span></div>',
    unsafe_allow_html=True,
)

# ---------------------------- KPIS ----------------------------
n = len(view)
miles = view["MILES*"].sum()
avg_miles = view["MILES*"].mean()
business = int(view["CATEGORY*"].astype(str).str.lower().eq("business").sum())
business_pct = business / n * 100 if n else 0
avg_duration = view.loc[view["DURATION_MIN"].between(0, 24*60), "DURATION_MIN"].mean()

k1,k2,k3,k4,k5 = st.columns(5)
k1.metric("TOTAL RIDES", f"{n:,}", "Records in selected period")
k2.metric("TOTAL DISTANCE", f"{miles:,.1f} mi", "Sum of recorded miles")
k3.metric("AVG. RIDE DISTANCE", f"{avg_miles:.2f} mi", "Miles per recorded ride")
k4.metric("BUSINESS RIDE SHARE", f"{business_pct:.1f}%", f"{business:,} business rides")
k5.metric("AVG. DURATION", f"{avg_duration:.1f} min" if pd.notna(avg_duration) else "N/A", "Valid start/end timestamps")

# ---------------------------- OVERVIEW LAYOUT ----------------------------
if page == "Executive Overview":
    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    left, right = st.columns([2.35, 1])
    with left:
        panel_heading("Ride Volume Over Time", "Recorded ride starts · daily aggregation")
        daily = view.groupby("DATE").size().reset_index(name="Rides")
        if not daily.empty:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=daily["DATE"], y=daily["Rides"], mode="lines+markers",
                name="Rides", line=dict(color=ORANGE, width=2.5),
                marker=dict(size=5, color=ORANGE),
                fill="tozeroy", fillcolor="rgba(242,139,53,.08)",
                hovertemplate="%{x}<br>Rides: %{y}<extra></extra>"
            ))
            if len(daily) >= 7:
                daily["Rolling"] = daily["Rides"].rolling(7, min_periods=1).mean()
                fig.add_trace(go.Scatter(x=daily["DATE"], y=daily["Rolling"], name="7-day average",
                                         mode="lines", line=dict(color=BLUE, width=1.5, dash="dot")))
            fig.update_layout(title="Daily ride activity", xaxis_title="", yaxis_title="Ride count")
            st.plotly_chart(chart_style(fig, 330), use_container_width=True)
    with right:
        panel_heading("AI-style Ride Insights", "Rule-based observations from the selected data")
        peak = int(view["HOUR"].mode().iloc[0]) if view["HOUR"].notna().any() else None
        top_day = view["DAY"].mode().iloc[0] if view["DAY"].notna().any() else "N/A"
        top_purpose = view["PURPOSE*"].value_counts().index[0]
        st.markdown(
            f'<div class="insight-card"><span class="tag">TOP ACTIVITY</span>'
            f'<div class="insight-title">{peak:02d}:00 is the most frequent start hour</div>'
            f'<div class="insight-text">This is the most common recorded ride start time in the filtered dataset.</div></div>'
            if peak is not None else "", unsafe_allow_html=True)
        st.markdown(
            f'<div class="insight-card"><span class="tag">WEEKLY PATTERN</span>'
            f'<div class="insight-title">{top_day}</div>'
            f'<div class="insight-text">Most frequently represented day among the selected ride records.</div></div>',
            unsafe_allow_html=True)
        st.markdown(
            f'<div class="insight-card"><span class="tag">RIDE PURPOSE</span>'
            f'<div class="insight-title">{top_purpose}</div>'
            f'<div class="insight-text">Most frequently recorded purpose in the selected records.</div></div>',
            unsafe_allow_html=True)
        st.caption("These are descriptive findings, not an AI forecast.")

    st.markdown('<div style="height:4px"></div>', unsafe_allow_html=True)
    a,b,c = st.columns([1.05,1.05,1.35])
    with a:
        panel_heading("Rides by Category")
        counts = view["CATEGORY*"].value_counts().rename_axis("Category").reset_index(name="Rides")
        fig = px.bar(counts.sort_values("Rides"), x="Rides", y="Category", orientation="h",
                     color="Rides", color_continuous_scale=["#7c3f1d", ORANGE])
        fig.update_layout(coloraxis_showscale=False, title="")
        st.plotly_chart(chart_style(fig, 265), use_container_width=True)
    with b:
        panel_heading("Ride Purpose Mix")
        p = view["PURPOSE*"].value_counts().head(6).rename_axis("Purpose").reset_index(name="Rides")
        fig = px.pie(p, names="Purpose", values="Rides", hole=.57,
                     color_discrete_sequence=[BLUE,ORANGE,TEAL,PURPLE,"#eab308","#ec4899"])
        fig.update_traces(textposition="inside", textinfo="percent")
        st.plotly_chart(chart_style(fig, 265), use_container_width=True)
    with c:
        panel_heading("Recent Ride Records")
        recent = view.sort_values("START_DATE*", ascending=False)[
            ["START_DATE*","CATEGORY*","START*","STOP*","MILES*"]
        ].head(7).copy()
        recent["START_DATE*"] = recent["START_DATE*"].dt.strftime("%d %b %Y, %H:%M")
        recent.columns = ["Start time","Category","Pickup","Drop-off","Miles"]
        st.dataframe(recent, use_container_width=True, hide_index=True, height=265)

elif page == "Ride Patterns":
    st.subheader("Ride Patterns & Distance Analysis")
    c1,c2 = st.columns(2)
    with c1:
        panel_heading("Distance Distribution")
        fig = px.histogram(view, x="MILES*", nbins=35, marginal="box",
                           color_discrete_sequence=[ORANGE])
        fig.update_layout(xaxis_title="Miles", yaxis_title="Ride count")
        st.plotly_chart(chart_style(fig, 360), use_container_width=True)
    with c2:
        panel_heading("Distance by Category")
        fig = px.box(view, x="CATEGORY*", y="MILES*", color="CATEGORY*",
                     color_discrete_sequence=[BLUE,ORANGE,TEAL,PURPLE], points="outliers")
        fig.update_layout(xaxis_title="", yaxis_title="Miles", showlegend=False)
        st.plotly_chart(chart_style(fig, 360), use_container_width=True)
    c3,c4 = st.columns(2)
    with c3:
        panel_heading("Average Miles by Purpose")
        agg = view.groupby("PURPOSE*")["MILES*"].mean().sort_values().tail(12).reset_index()
        fig = px.bar(agg, x="MILES*", y="PURPOSE*", orientation="h",
                     color_discrete_sequence=[TEAL])
        st.plotly_chart(chart_style(fig, 350), use_container_width=True)
    with c4:
        panel_heading("Day vs Night Ride Distance")
        view2 = view.copy()
        view2["Day / Night"] = np.where(view2["HOUR"].between(6,17), "Day", "Night")
        fig = px.violin(view2, x="Day / Night", y="MILES*", color="Day / Night",
                        box=True, points=False, color_discrete_sequence=[BLUE,ORANGE])
        fig.update_layout(showlegend=False)
        st.plotly_chart(chart_style(fig, 350), use_container_width=True)

elif page == "Time Intelligence":
    st.subheader("Time Intelligence & Peak Activity")
    h1,h2 = st.columns(2)
    with h1:
        panel_heading("Hourly Ride Distribution")
        hourly = view.groupby("HOUR").size().reindex(range(24), fill_value=0).reset_index(name="Rides")
        fig = px.bar(hourly, x="HOUR", y="Rides", color="Rides",
                     color_continuous_scale=["#3b2b22",ORANGE])
        fig.update_layout(coloraxis_showscale=False, xaxis_title="Hour (24-hour clock)")
        st.plotly_chart(chart_style(fig, 340), use_container_width=True)
    with h2:
        panel_heading("Monthly Ride Trend")
        monthly = view.groupby("MONTH").size().reset_index(name="Rides")
        fig = px.line(monthly, x="MONTH", y="Rides", markers=True,
                      color_discrete_sequence=[TEAL])
        fig.update_traces(line_width=3)
        st.plotly_chart(chart_style(fig, 340), use_container_width=True)
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    heat = view.pivot_table(index="DAY", columns="HOUR", values="MILES*", aggfunc="count", fill_value=0)
    heat = heat.reindex(order).reindex(columns=range(24), fill_value=0)
    panel_heading("Weekly Activity Heatmap")
    fig = go.Figure(go.Heatmap(
        z=heat.values, x=list(range(24)), y=heat.index,
        colorscale=[[0,"#111b29"],[.45,"#6a3c22"],[1,ORANGE]],
        hovertemplate="%{y}<br>%{x}:00<br>Rides: %{z}<extra></extra>",
        colorbar=dict(title="Rides")
    ))
    st.plotly_chart(chart_style(fig, 350), use_container_width=True)

elif page == "Locations & Routes":
    st.subheader("Location & Route Intelligence")
    l1,l2 = st.columns(2)
    with l1:
        panel_heading("Top Pickup Locations")
        pickups = view["START*"].value_counts().head(12).sort_values().reset_index()
        pickups.columns = ["Location","Rides"]
        fig = px.bar(pickups, x="Rides", y="Location", orientation="h",
                     color_discrete_sequence=[BLUE])
        st.plotly_chart(chart_style(fig, 390), use_container_width=True)
    with l2:
        panel_heading("Top Drop-off Locations")
        drops = view["STOP*"].value_counts().head(12).sort_values().reset_index()
        drops.columns = ["Location","Rides"]
        fig = px.bar(drops, x="Rides", y="Location", orientation="h",
                     color_discrete_sequence=[ORANGE])
        st.plotly_chart(chart_style(fig, 390), use_container_width=True)
    panel_heading("Most Frequent Routes")
    routes = view.groupby("ROUTE").agg(
        Rides=("MILES*","size"), Total_Miles=("MILES*","sum"),
        Average_Miles=("MILES*","mean")
    ).sort_values("Rides", ascending=False).head(20).reset_index()
    routes.columns = ["Route","Rides","Total miles","Average miles"]
    st.dataframe(routes.style.format({"Total miles":"{:.2f}","Average miles":"{:.2f}"}),
                 use_container_width=True, hide_index=True)

elif page == "Data Quality":
    st.subheader("Data Quality & Preprocessing")
    q1,q2,q3 = st.columns(3)
    q1.metric("Original rows", f"{len(original):,}")
    q2.metric("Exact duplicate rows", f"{int(original.duplicated().sum()):,}")
    q3.metric("Missing cells", f"{int(original.isna().sum().sum()):,}")
    quality = pd.DataFrame({
        "Column": original.columns,
        "Data type": [str(original[c].dtype) for c in original.columns],
        "Missing values": [int(original[c].isna().sum()) for c in original.columns],
        "Missing (%)": [round(original[c].isna().mean()*100,2) for c in original.columns],
        "Unique values": [int(original[c].nunique(dropna=True)) for c in original.columns],
    })
    panel_heading("Column-level quality report")
    st.dataframe(quality, use_container_width=True, hide_index=True)
    st.info("Dashboard preprocessing: date parsing, numeric distance conversion, text whitespace cleanup, missing category/purpose labels, and derived hour/day/month/duration/route fields. Original data is not modified.")
    panel_heading("Data limitations")
    st.warning("The supplied dataset does not contain fare, revenue, passenger/customer IDs, surge pricing, or external demand data. Therefore this dashboard does not fabricate fare trends, revenue KPIs, customer churn, or demand forecasts.")

elif page == "Data Explorer":
    st.subheader("Data Explorer & Downloads")
    query = st.text_input("Search pickup, drop-off or ride purpose")
    result = view.copy()
    if query.strip():
        mask = (
            result["START*"].astype(str).str.contains(query, case=False, na=False)
            | result["STOP*"].astype(str).str.contains(query, case=False, na=False)
            | result["PURPOSE*"].astype(str).str.contains(query, case=False, na=False)
        )
        result = result[mask]
    st.caption(f"{len(result):,} records found")
    st.dataframe(result, use_container_width=True, hide_index=True, height=480)
    st.download_button("Download filtered rides CSV", result.to_csv(index=False).encode("utf-8"),
                       "uber_filtered_rides.csv", "text/csv")
    summary = pd.DataFrame({
        "Metric":["Total rides","Total miles","Average miles","Business rides","Business ride share (%)"],
        "Value":[len(view),round(view["MILES*"].sum(),2),round(view["MILES*"].mean(),2),
                 business,round(business_pct,2)]
    })
    st.download_button("Download KPI summary CSV", summary.to_csv(index=False).encode("utf-8"),
                       "uber_kpi_summary.csv", "text/csv")

# ---------------------------- FOOTNOTE ----------------------------
st.markdown("---")
st.sidebar.markdown(
    '<div class="brand">◈ <span>UBER</span> RIDE ANALYTICS</div>',
    unsafe_allow_html=True
)
