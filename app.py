import io
from html import escape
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

# ---------------------------- CONSTANTS ----------------------------
ORANGE, BLUE, TEAL, PURPLE, MUTED = "#f28b35", "#4d9de0", "#36b7a0", "#a78bfa", "#91a2b8"
PALETTE = [BLUE, ORANGE, TEAL, PURPLE, "#eab308", "#ec4899"]
DAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
PERIOD_ORDER = ["Morning", "Afternoon", "Evening", "Night"]
PAGES = ["Executive Overview", "Ride Patterns", "Time Intelligence",
         "Locations & Routes", "Data Quality", "Data Explorer"]
REQUIRED = ["START_DATE*", "END_DATE*", "CATEGORY*", "START*", "STOP*", "MILES*", "PURPOSE*"]
EXTREME_MILES = 9999  # placeholder value used in the raw data for bad records

# ---------------------------- DESIGN SYSTEM ----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {
    background: radial-gradient(ellipse at 15% 0%, #111e31 0%, #080d16 42%, #070b13 100%);
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: rgba(7,11,19,.85); backdrop-filter: blur(6px); }
.block-container { max-width: 1600px; padding: 1.2rem 1.4rem 2.4rem; }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0c1421 0%, #0a111c 100%);
    border-right: 1px solid rgba(134,157,187,.15);
}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 7px 10px; border-radius: 8px; font-size: 13.5px; width: 100%;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: #17263a; }
h1,h2,h3 { font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -.2px; }

/* KPI cards */
.kpi {
    background: linear-gradient(145deg,#131f30,#101a29);
    border: 1px solid rgba(142,163,190,.16); border-radius: 12px;
    padding: 15px 16px; min-height: 112px;
    box-shadow: 0 8px 22px rgba(0,0,0,.18);
    transition: transform .15s ease, border-color .15s ease;
}
.kpi:hover { transform: translateY(-2px); border-color: rgba(242,139,53,.45); }
.kpi-label { color:#9eafc4; font-size:11px; font-weight:600; letter-spacing:.7px; }
.kpi-value { color:#f3f6fb; font:700 27px 'Space Grotesk'; margin:6px 0 4px; }
.kpi-sub   { color:#7f92a9; font-size:11px; }

.panel-title { color:#eef4fb; font:600 15px 'Space Grotesk'; padding:2px 0 4px; }
.panel-note  { color:#8597ad; font-size:11.5px; margin-bottom:6px; }
.brand { font:700 17px 'Space Grotesk'; color:#f4f7fb; padding:4px 0 6px; letter-spacing:.2px; }
.brand span { color:#f28b35; }
.topline {
    display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap;
    padding: 6px 2px 16px; border-bottom: 1px solid rgba(134,157,187,.12); margin-bottom: 18px;
}
.top-title { font: 600 20px 'Space Grotesk'; color:#eaf0f8; }
.top-sub { color:#8294aa; font-size:12px; margin-top:2px; }
.tag {
    display:inline-block; border:1px solid rgba(242,139,53,.35); color:#f6a45f;
    background:rgba(242,139,53,.09); padding:5px 10px; border-radius:999px;
    font-size:10.5px; font-weight:700; letter-spacing:.4px; white-space:nowrap;
}
.insight-card {
    background: linear-gradient(145deg,#172437,#111b2a);
    border:1px solid rgba(242,139,53,.22); border-radius:12px; padding:13px 14px; margin-bottom:10px;
}
.insight-title { font:600 15px 'Space Grotesk'; color:#f3f6fb; margin:7px 0 4px; }
.insight-text { color:#9eafc4; font-size:12px; line-height:1.5; }
.stTabs [data-baseweb="tab"] { background:#111d2c; border-radius:7px 7px 0 0; }
.stTabs [aria-selected="true"] { background:#20334b !important; }
.stButton button, .stDownloadButton button { border-radius:8px; font-weight:600; }
[data-testid="stDataFrame"] { border:1px solid rgba(134,157,187,.15); border-radius:10px; }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)


# ---------------------------- HELPERS ----------------------------
def chart_style(fig, height=300):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#dbe5f1", size=11),
        title=dict(text=fig.layout.title.text or "", font=dict(family="Space Grotesk", size=14, color="#eef4fb")),
        margin=dict(l=12, r=12, t=40 if fig.layout.title.text else 14, b=22),
        height=height,
        legend=dict(orientation="h", y=1.12, x=0, bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#17263a", font_color="#fff"),
    )
    fig.update_xaxes(gridcolor="rgba(145,162,184,.10)", zerolinecolor="rgba(145,162,184,.12)")
    fig.update_yaxes(gridcolor="rgba(145,162,184,.10)", zerolinecolor="rgba(145,162,184,.12)")
    return fig


def show(fig, height=300):
    st.plotly_chart(chart_style(fig, height), width="stretch", config={"displayModeBar": False})


def panel(title, note=None):
    st.markdown(f'<div class="panel-title">{title}</div>', unsafe_allow_html=True)
    if note:
        st.markdown(f'<div class="panel-note">{note}</div>', unsafe_allow_html=True)


def kpi(col, label, value, sub=""):
    col.markdown(
        f'<div class="kpi"><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div><div class="kpi-sub">{sub}</div></div>',
        unsafe_allow_html=True)


def insight(tag, title, text):
    st.markdown(
        f'<div class="insight-card"><span class="tag">{tag}</span>'
        f'<div class="insight-title">{escape(str(title))}</div>'
        f'<div class="insight-text">{text}</div></div>', unsafe_allow_html=True)


def empty_note(msg="Not enough data for this chart with the current filters."):
    st.info(msg)


# ---------------------------- DATA ----------------------------
@st.cache_data(show_spinner="Preparing Uber ride data...")
def load_data(file_bytes):
    if file_bytes is not None:
        original = pd.read_csv(io.BytesIO(file_bytes), encoding="utf-8-sig")
    else:
        options = [Path("Dataset/Uber_Drive.csv"), Path("Uber_Drive.csv"), Path("data/Uber_Drive.csv"),
                   Path(__file__).parent / "Dataset" / "Uber_Drive.csv"]
        path = next((p for p in options if p.exists()), None)
        if path is None:
            return None, None, None
        original = pd.read_csv(path, encoding="utf-8-sig")

    missing = [c for c in REQUIRED if c not in original.columns]
    if missing:
        raise ValueError("Missing expected dataset columns: " + ", ".join(missing))

    log = [("Original records", 0, len(original))]

    def step(label, before, after):
        log.append((label, before - after, after))

    df = original.drop_duplicates().copy()
    step("Exact duplicate rows", len(original), len(df))

    df["START_DATE*"] = pd.to_datetime(df["START_DATE*"], errors="coerce", format="mixed")
    df["END_DATE*"] = pd.to_datetime(df["END_DATE*"], errors="coerce", format="mixed")
    df["MILES*"] = pd.to_numeric(df["MILES*"], errors="coerce")

    n = len(df)
    df = df.dropna(subset=["START_DATE*", "MILES*"]).copy()
    step("Unreadable start date or distance", n, len(df))

    n = len(df)
    df = df[df["MILES*"] >= 0].copy()
    step("Negative distance", n, len(df))

    n = len(df)
    df = df[df["MILES*"] < EXTREME_MILES].copy()
    step(f"Extreme distance (≥ {EXTREME_MILES:,} mi)", n, len(df))

    for col in ["CATEGORY*", "START*", "STOP*", "PURPOSE*"]:
        df[col] = df[col].astype("string").str.strip().replace({"": pd.NA, "nan": pd.NA})
    df["CATEGORY*"] = df["CATEGORY*"].fillna("Unknown").astype(str)
    df["PURPOSE*"] = df["PURPOSE*"].fillna("Unspecified").astype(str)
    df["START*"] = df["START*"].fillna("Unknown").astype(str)
    df["STOP*"] = df["STOP*"].fillna("Unknown").astype(str)

    s = df["START_DATE*"]
    df["HOUR"] = s.dt.hour
    df["DAY"] = pd.Categorical(s.dt.day_name(), categories=DAY_ORDER, ordered=True)
    df["MONTH"] = s.dt.to_period("M").dt.to_timestamp()
    df["DATE"] = s.dt.normalize()
    dur = (df["END_DATE*"] - s).dt.total_seconds() / 60
    df["DURATION_MIN"] = dur.where(dur.between(0, 24 * 60))      # invalid durations -> NaN
    df["PERIOD"] = pd.Categorical(np.select(
        [df["HOUR"].between(5, 11), df["HOUR"].between(12, 16), df["HOUR"].between(17, 20)],
        PERIOD_ORDER[:3], default="Night"), categories=PERIOD_ORDER, ordered=True)
    df["ROUTE"] = df["START*"] + " → " + df["STOP*"]
    df["SAME_PLACE"] = df["START*"] == df["STOP*"]
    df["BAND"] = pd.cut(df["MILES*"], [-0.01, 2, 5, 10, 25, np.inf],
                        labels=["0–2 mi", "2–5 mi", "5–10 mi", "10–25 mi", "25+ mi"])
    return original, df.reset_index(drop=True), log


# ---------------------------- SIDEBAR: DATA ----------------------------
st.sidebar.markdown('<div class="brand">◈ <span>UBER</span> RIDE ANALYTICS</div>', unsafe_allow_html=True)
st.sidebar.caption("RIDE INTELLIGENCE PLATFORM")
uploaded = st.sidebar.file_uploader("Upload your own CSV (optional)", type=["csv"])
try:
    original, df, clean_log = load_data(uploaded.getvalue() if uploaded else None)
except Exception as error:
    st.error(f"Dataset error: {error}")
    st.stop()

if df is None:
    st.warning("Could not find the CSV automatically. Upload Uber_Drive.csv in the sidebar, "
               "or place it in Dataset/Uber_Drive.csv.")
    st.stop()
if df.empty:
    st.error("No valid rides left after cleaning. Please check the file.")
    st.stop()

st.sidebar.markdown("---")
page = st.sidebar.radio("Navigate", PAGES, label_visibility="collapsed")
st.sidebar.markdown("---")

# ---------------------------- SIDEBAR: FILTERS ----------------------------
d_min, d_max = df["DATE"].min().date(), df["DATE"].max().date()
m_max = float(np.ceil(df["MILES*"].max()))
sig = f"{len(original)}_{d_min}_{d_max}"
if "ver" not in st.session_state:
    st.session_state.ver = 0
k = f"{sig}_{st.session_state.ver}"          # changing the key resets every filter widget

hdr, btn = st.sidebar.columns([1.4, 1])
hdr.markdown("### FILTERS")
btn.button("Reset", on_click=lambda: st.session_state.update(ver=st.session_state.ver + 1),
           width="stretch")

date_range = st.sidebar.date_input("Date range", value=(d_min, d_max), min_value=d_min,
                                   max_value=d_max, key=f"dates_{k}")
cats = sorted(df["CATEGORY*"].unique())
chosen_cats = st.sidebar.multiselect("Ride category", cats, default=cats, key=f"cats_{k}")
purps = sorted(df["PURPOSE*"].unique())
chosen_purps = st.sidebar.multiselect("Ride purpose", purps, default=purps, key=f"purps_{k}")
miles_rng = st.sidebar.slider("Distance (miles)", 0.0, m_max, (0.0, m_max), key=f"miles_{k}")
trip_type = st.sidebar.selectbox("Trip type", ["All rides", "Between different places", "Within the same place"],
                                 key=f"type_{k}")
st.sidebar.markdown("---")
st.sidebar.caption(f"Source records · {len(original):,}  |  Clean records · {len(df):,}")

# ---------------------------- APPLY FILTERS ----------------------------
if isinstance(date_range, (tuple, list)):
    start_d, end_d = (date_range[0], date_range[-1])
else:
    start_d = end_d = date_range
view = df[(df["DATE"] >= pd.Timestamp(start_d)) & (df["DATE"] <= pd.Timestamp(end_d))]
view = view[view["CATEGORY*"].isin(chosen_cats) & view["PURPOSE*"].isin(chosen_purps)]
view = view[view["MILES*"].between(*miles_rng)]
if trip_type == "Between different places":
    view = view[~view["SAME_PLACE"]]
elif trip_type == "Within the same place":
    view = view[view["SAME_PLACE"]]

# ---------------------------- TOP BAR ----------------------------
st.markdown(
    f'<div class="topline"><div><div class="top-title">{page}</div>'
    f'<div class="top-sub">{start_d:%d %b %Y} → {end_d:%d %b %Y}</div></div>'
    f'<span class="tag">{len(view):,} OF {len(df):,} RIDES SHOWN</span></div>',
    unsafe_allow_html=True)

if view.empty:
    st.warning("No rides match the current filters. Try widening them or press **Reset** in the sidebar.")
    st.stop()

# ---------------------------- KPIs ----------------------------
n = len(view)
miles = view["MILES*"].sum()
business = int(view["CATEGORY*"].str.lower().eq("business").sum())
valid_dur = view.dropna(subset=["DURATION_MIN"])
avg_dur = valid_dur["DURATION_MIN"].mean() if len(valid_dur) else np.nan
speed = (valid_dur["MILES*"].sum() / (valid_dur["DURATION_MIN"].sum() / 60)
         if len(valid_dur) and valid_dur["DURATION_MIN"].sum() > 0 else np.nan)
active_days = view["DATE"].nunique()

c1, c2, c3, c4, c5 = st.columns(5)
kpi(c1, "TOTAL RIDES", f"{n:,}", f"{n / len(df) * 100:.0f}% of all clean rides")
kpi(c2, "TOTAL DISTANCE", f"{miles:,.0f} mi", f"over {active_days:,} active days")
kpi(c3, "AVG. DISTANCE", f"{view['MILES*'].mean():.1f} mi", f"median {view['MILES*'].median():.1f} mi")
kpi(c4, "BUSINESS SHARE", f"{business / n * 100:.1f}%", f"{business:,} business rides")
kpi(c5, "AVG. DURATION", f"{avg_dur:.0f} min" if pd.notna(avg_dur) else "N/A",
    f"avg speed {speed:.0f} mph" if pd.notna(speed) else "no valid timestamps")
st.markdown('<div style="height:14px"></div>', unsafe_allow_html=True)

# ============================================================
# PAGES
# ============================================================
if page == "Executive Overview":
    left, right = st.columns([2.35, 1])
    with left:
        gran = st.radio("Group by", ["Daily", "Weekly", "Monthly"], horizontal=True,
                        label_visibility="collapsed")
        rule = {"Daily": "D", "Weekly": "W-MON", "Monthly": "MS"}[gran]
        ts = view.set_index("START_DATE*").resample(rule).size().rename("Rides").reset_index()
        panel(f"Ride volume · {gran.lower()}", "Number of rides started in each period")
        fig = go.Figure()
        if gran == "Daily":
            fig.add_trace(go.Scatter(x=ts["START_DATE*"], y=ts["Rides"], name="Rides", mode="lines",
                                     line=dict(color=ORANGE, width=2), fill="tozeroy",
                                     fillcolor="rgba(242,139,53,.10)"))
            if len(ts) >= 7:
                fig.add_trace(go.Scatter(x=ts["START_DATE*"], y=ts["Rides"].rolling(7, min_periods=1).mean(),
                                         name="7-day average", mode="lines",
                                         line=dict(color=BLUE, width=2, dash="dot")))
        else:
            fig.add_trace(go.Bar(x=ts["START_DATE*"], y=ts["Rides"], name="Rides", marker_color=ORANGE))
        fig.update_layout(xaxis_title="", yaxis_title="Rides")
        show(fig, 330)
    with right:
        panel("Key insights", "Generated from the filtered rides")
        hourly = view["HOUR"].value_counts()
        peak = int(hourly.idxmax())
        insight("PEAK HOUR", f"{peak:02d}:00 – {peak:02d}:59",
                f"{hourly.max() / n * 100:.0f}% of rides start in this hour.")
        dow = view["DAY"].value_counts()
        insight("BUSIEST DAY", dow.idxmax(), f"{dow.max():,} rides · {dow.max() / n * 100:.0f}% of the total.")
        rt = view[~view["SAME_PLACE"] & (view["START*"] != "Unknown") & (view["STOP*"] != "Unknown")]["ROUTE"]
        rt = rt if len(rt) else view["ROUTE"]
        insight("TOP ROUTE", rt.value_counts().index[0], f"Travelled {rt.value_counts().iloc[0]:,} times.")
        lg = view.loc[view["MILES*"].idxmax()]
        insight("LONGEST RIDE", f"{lg['MILES*']:.1f} miles",
                f"{escape(lg['ROUTE'])} on {lg['START_DATE*']:%d %b %Y}.")

    a, b, c = st.columns([1.05, 1.05, 1.35])
    with a:
        panel("Rides by category")
        counts = view["CATEGORY*"].value_counts().rename_axis("Category").reset_index(name="Rides")
        fig = px.bar(counts.sort_values("Rides"), x="Rides", y="Category", orientation="h",
                     text="Rides", color_discrete_sequence=[ORANGE])
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(yaxis_title="")
        show(fig, 280)
    with b:
        panel("Ride purpose mix")
        hide_unspec = st.toggle("Hide 'Unspecified'", value=True,
                                help="About half of the raw records have no purpose recorded.")
        pdata = view[view["PURPOSE*"] != "Unspecified"] if hide_unspec else view
        p = pdata["PURPOSE*"].value_counts().head(6).rename_axis("Purpose").reset_index(name="Rides")
        if p.empty:
            empty_note()
        else:
            fig = px.pie(p, names="Purpose", values="Rides", hole=.58, color_discrete_sequence=PALETTE)
            fig.update_traces(textposition="inside", textinfo="percent")
            fig.update_layout(legend=dict(orientation="v", y=0.5, x=1.0))
            show(fig, 245)
    with c:
        panel("Most recent rides")
        recent = view.sort_values("START_DATE*", ascending=False)[
            ["START_DATE*", "CATEGORY*", "START*", "STOP*", "MILES*"]].head(8)
        recent.columns = ["Start time", "Category", "Pickup", "Drop-off", "Miles"]
        st.dataframe(recent, width="stretch", hide_index=True, height=280,
                     column_config={"Start time": st.column_config.DatetimeColumn(format="DD MMM YYYY, HH:mm"),
                                    "Miles": st.column_config.NumberColumn(format="%.1f")})

elif page == "Ride Patterns":
    c1, c2 = st.columns(2)
    with c1:
        panel("Distance distribution", "Most rides are short; the box on top shows the spread")
        fig = px.histogram(view, x="MILES*", nbins=35, marginal="box", color_discrete_sequence=[ORANGE])
        fig.update_layout(xaxis_title="Miles", yaxis_title="Rides")
        show(fig, 360)
    with c2:
        panel("Distance by category")
        fig = px.box(view, x="CATEGORY*", y="MILES*", color="CATEGORY*", color_discrete_sequence=PALETTE,
                     points="outliers")
        fig.update_layout(xaxis_title="", yaxis_title="Miles", showlegend=False)
        show(fig, 360)
    c3, c4 = st.columns(2)
    with c3:
        panel("Average miles by purpose")
        agg = (view[view["PURPOSE*"] != "Unspecified"].groupby("PURPOSE*")["MILES*"]
               .agg(["mean", "size"]).sort_values("mean").tail(12).reset_index())
        if agg.empty:
            empty_note()
        else:
            fig = px.bar(agg, x="mean", y="PURPOSE*", orientation="h", text=agg["mean"].round(1),
                         hover_data={"size": True}, color_discrete_sequence=[TEAL])
            fig.update_traces(textposition="outside", cliponaxis=False)
            fig.update_layout(xaxis_title="Average miles", yaxis_title="")
            show(fig, 350)
    with c4:
        panel("Ride length bands", "How many rides fall in each distance range")
        bands = view["BAND"].value_counts().sort_index().rename_axis("Band").reset_index(name="Rides")
        fig = px.bar(bands, x="Band", y="Rides", text="Rides", color_discrete_sequence=[BLUE])
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(xaxis_title="", yaxis_title="Rides")
        show(fig, 350)
    panel("Business vs Personal over time", "Monthly rides split by category")
    mc = view.groupby(["MONTH", "CATEGORY*"]).size().reset_index(name="Rides")
    fig = px.bar(mc, x="MONTH", y="Rides", color="CATEGORY*", barmode="stack", color_discrete_sequence=PALETTE)
    fig.update_layout(xaxis_title="", legend_title_text="")
    show(fig, 320)

elif page == "Time Intelligence":
    h1, h2 = st.columns(2)
    with h1:
        panel("Rides by hour of day", "Peak hour highlighted")
        hourly = view.groupby("HOUR").size().reindex(range(24), fill_value=0)
        fig = go.Figure(go.Bar(x=hourly.index, y=hourly.values,
                               marker_color=[ORANGE if v == hourly.max() else "#4a5e78" for v in hourly.values],
                               hovertemplate="%{x}:00 · %{y} rides<extra></extra>"))
        fig.update_layout(xaxis_title="Hour (24-hour clock)", yaxis_title="Rides")
        fig.update_xaxes(dtick=2)
        show(fig, 330)
    with h2:
        panel("Rides by day of week", "Busiest day highlighted")
        dow = view["DAY"].value_counts().reindex(DAY_ORDER, fill_value=0)
        fig = go.Figure(go.Bar(x=dow.index, y=dow.values,
                               marker_color=[ORANGE if v == dow.max() else "#4a5e78" for v in dow.values]))
        fig.update_layout(xaxis_title="", yaxis_title="Rides")
        show(fig, 330)
    t1, t2 = st.columns([1.6, 1])
    with t1:
        panel("Monthly trend", "Rides (bars) and total miles (line)")
        mm = view.groupby("MONTH").agg(Rides=("MILES*", "size"), Miles=("MILES*", "sum")).reset_index()
        fig = go.Figure()
        fig.add_bar(x=mm["MONTH"], y=mm["Rides"], name="Rides", marker_color=TEAL)
        fig.add_scatter(x=mm["MONTH"], y=mm["Miles"], name="Total miles", yaxis="y2",
                        mode="lines+markers", line=dict(color=ORANGE, width=2.5))
        fig.update_layout(yaxis=dict(title="Rides"),
                          yaxis2=dict(title="Miles", overlaying="y", side="right", showgrid=False))
        fig.update_xaxes(tickformat="%b %Y")
        show(fig, 320)
    with t2:
        panel("Time of day", "Morning 5–11 · Afternoon 12–16 · Evening 17–20")
        pc = view["PERIOD"].value_counts().reindex(PERIOD_ORDER, fill_value=0).rename_axis("Period").reset_index(name="Rides")
        fig = px.pie(pc, names="Period", values="Rides", hole=.58, color_discrete_sequence=PALETTE)
        fig.update_traces(textinfo="percent", sort=False)
        fig.update_layout(legend=dict(orientation="v", y=0.5, x=1.0))
        show(fig, 300)
    panel("Weekly activity heatmap", "Which day and hour combinations are busiest")
    heat = (view.pivot_table(index="DAY", columns="HOUR", values="MILES*", aggfunc="count",
                             fill_value=0, observed=False)
            .reindex(DAY_ORDER).reindex(columns=range(24), fill_value=0).fillna(0))
    fig = go.Figure(go.Heatmap(z=heat.values, x=list(range(24)), y=heat.index,
                               colorscale=[[0, "#111b29"], [.45, "#6a3c22"], [1, ORANGE]],
                               hovertemplate="%{y} · %{x}:00<br>Rides: %{z}<extra></extra>",
                               colorbar=dict(title="Rides")))
    fig.update_xaxes(dtick=2, title="Hour of day")
    fig.update_yaxes(autorange="reversed")
    show(fig, 340)

elif page == "Locations & Routes":
    l1, l2 = st.columns(2)
    known = view[(view["START*"] != "Unknown")]
    with l1:
        panel("Top pickup locations")
        pk = known["START*"].value_counts().head(12).sort_values().rename_axis("Location").reset_index(name="Rides")
        fig = px.bar(pk, x="Rides", y="Location", orientation="h", text="Rides", color_discrete_sequence=[BLUE])
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(yaxis_title="")
        show(fig, 400)
    with l2:
        panel("Top drop-off locations")
        dp = view[view["STOP*"] != "Unknown"]["STOP*"].value_counts().head(12).sort_values() \
            .rename_axis("Location").reset_index(name="Rides")
        fig = px.bar(dp, x="Rides", y="Location", orientation="h", text="Rides", color_discrete_sequence=[ORANGE])
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(yaxis_title="")
        show(fig, 400)
    panel("Most frequent routes")
    only_diff = st.toggle("Only routes between different places", value=False,
                          help="Many rides start and end in the same city.")
    rsrc = view[~view["SAME_PLACE"]] if only_diff else view
    routes = (rsrc.groupby("ROUTE").agg(Rides=("MILES*", "size"), Total=("MILES*", "sum"),
                                        Average=("MILES*", "mean"))
              .sort_values("Rides", ascending=False).head(20).reset_index())
    routes.columns = ["Route", "Rides", "Total miles", "Average miles"]
    st.dataframe(routes, width="stretch", hide_index=True,
                 column_config={
                     "Rides": st.column_config.ProgressColumn("Rides", format="%d", min_value=0,
                                                              max_value=int(routes["Rides"].max()) if len(routes) else 1),
                     "Total miles": st.column_config.NumberColumn(format="%.1f"),
                     "Average miles": st.column_config.NumberColumn(format="%.1f")})

elif page == "Data Quality":
    q1, q2, q3, q4 = st.columns(4)
    kpi(q1, "ORIGINAL ROWS", f"{len(original):,}", "as uploaded")
    kpi(q2, "CLEAN ROWS", f"{len(df):,}", f"{len(df) / len(original) * 100:.1f}% kept")
    kpi(q3, "DUPLICATE ROWS", f"{int(original.duplicated().sum()):,}", "exact copies removed")
    kpi(q4, "MISSING CELLS", f"{int(original.isna().sum().sum()):,}", "mostly the PURPOSE column")
    st.markdown('<div style="height:14px"></div>', unsafe_allow_html=True)

    g1, g2 = st.columns([1, 1.2])
    with g1:
        panel("Cleaning log", "Rows removed at each step")
        log_df = pd.DataFrame(clean_log, columns=["Step", "Rows removed", "Rows remaining"])
        st.dataframe(log_df, width="stretch", hide_index=True)
        st.caption("Missing category / purpose / place names are kept and labelled "
                   "'Unknown' or 'Unspecified' instead of dropping the ride. "
                   "Durations outside 0–24 hours are ignored in duration KPIs.")
    with g2:
        panel("Missing values by column")
        miss = (original.isna().mean() * 100).round(1).rename_axis("Column").reset_index(name="Missing %")
        fig = px.bar(miss.sort_values("Missing %"), x="Missing %", y="Column", orientation="h",
                     text="Missing %", color_discrete_sequence=[ORANGE])
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(yaxis_title="", xaxis_range=[0, max(10, miss["Missing %"].max() * 1.2)])
        show(fig, 280)

    panel("Column-level quality report")
    quality = pd.DataFrame({
        "Column": original.columns,
        "Data type": [str(original[c].dtype) for c in original.columns],
        "Missing values": [int(original[c].isna().sum()) for c in original.columns],
        "Missing (%)": [round(original[c].isna().mean() * 100, 2) for c in original.columns],
        "Unique values": [int(original[c].nunique(dropna=True)) for c in original.columns],
    })
    st.dataframe(quality, width="stretch", hide_index=True)
    st.info("Preprocessing: date parsing, numeric distance conversion, text whitespace cleanup, "
            "labelling of missing values, and derived hour / day / month / duration / route fields. "
            "The original file is never modified.")
    st.warning("The dataset has no fare, revenue, passenger/customer IDs, surge pricing or external demand "
               "data, so this dashboard does not invent fare trends, revenue KPIs, churn or forecasts.")

elif page == "Data Explorer":
    sc, cc = st.columns([1.2, 1])
    query = sc.text_input("Search pickup, drop-off or purpose", placeholder="e.g. Cary, Meeting…")
    all_cols = ["START_DATE*", "END_DATE*", "CATEGORY*", "START*", "STOP*", "MILES*", "PURPOSE*",
                "DURATION_MIN", "PERIOD", "DAY"]
    cols = cc.multiselect("Columns to show", all_cols, default=all_cols[:7])
    result = view
    if query.strip():
        q = query.strip()
        mask = (result["START*"].str.contains(q, case=False, regex=False)
                | result["STOP*"].str.contains(q, case=False, regex=False)
                | result["PURPOSE*"].str.contains(q, case=False, regex=False))
        result = result[mask]
    st.caption(f"{len(result):,} records found")
    st.dataframe(result[cols] if cols else result, width="stretch", hide_index=True, height=480,
                 column_config={
                     "START_DATE*": st.column_config.DatetimeColumn("Start", format="DD MMM YYYY, HH:mm"),
                     "END_DATE*": st.column_config.DatetimeColumn("End", format="DD MMM YYYY, HH:mm"),
                     "MILES*": st.column_config.NumberColumn("Miles", format="%.1f"),
                     "DURATION_MIN": st.column_config.NumberColumn("Minutes", format="%.0f")})
    d1, d2, _ = st.columns([1, 1, 2])
    d1.download_button("⬇ Filtered rides (CSV)", result.to_csv(index=False).encode("utf-8"),
                       "uber_filtered_rides.csv", "text/csv", width="stretch")
    summary = pd.DataFrame({
        "Metric": ["Total rides", "Total miles", "Average miles", "Business rides", "Business ride share (%)"],
        "Value": [n, round(miles, 2), round(view["MILES*"].mean(), 2), business, round(business / n * 100, 2)]})
    d2.download_button("⬇ KPI summary (CSV)", summary.to_csv(index=False).encode("utf-8"),
                       "uber_kpi_summary.csv", "text/csv", width="stretch")

st.markdown("---")
st.caption("Uber Ride History Analytics · descriptive analysis of the supplied ride records")