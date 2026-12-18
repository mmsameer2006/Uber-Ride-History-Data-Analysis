# 🚘 UBER RIDE HISTORY ANALYTICS

<h3 align="center">An End-to-End Data Science & Interactive Analytics Project</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas">
  <img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly">
</p>

<p align="center">
  <b>Transforming Raw Uber Ride Data into Meaningful Insights</b>
</p>

---

## 📌 PROJECT OVERVIEW

The **Uber Ride History Analytics Project** is an end-to-end data analytics project built with Python and Streamlit.

It covers cleaning raw ride records, exploring ride patterns, analysing travel distances, finding peak activity periods, and presenting the findings in an interactive dashboard.

The project combines data preprocessing, exploratory data analysis (EDA), data visualization, and interactive analytics in one place.

---

## 🎯 PROJECT OBJECTIVES

- Clean and preprocess raw Uber ride data.
- Identify missing values and duplicate records.
- Analyze ride categories and purposes.
- Understand daily, weekly and hourly ride patterns.
- Explore travel distance distributions.
- Analyze pickup and drop-off locations and frequent routes.
- Build an interactive analytics dashboard with filters.
- Present findings through meaningful visualizations.

---

## 🛠️ TECHNOLOGIES USED

| Technology | Purpose |
|:---|:---|
| Python | Core programming |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive visualizations |
| Streamlit | Web dashboard |
| Jupyter Notebook | Exploratory data analysis |

---

## 🔄 PROJECT WORKFLOW

```mermaid
flowchart TD
    A["📂 Raw Uber Dataset"] --> B["🔍 Data Inspection"]
    B --> C["🧹 Data Cleaning"]
    C --> D["📊 Exploratory Data Analysis"]
    D --> E["📈 Data Visualization"]
    E --> F["💻 Streamlit Dashboard"]
    F --> G["💡 Insights & Findings"]

    style A fill:#172554,color:#fff
    style C fill:#075985,color:#fff
    style F fill:#9a3412,color:#fff
    style G fill:#166534,color:#fff
```

---

## ✨ DASHBOARD HIGHLIGHTS

- **Dark theme** with an orange accent, configured through `.streamlit/config.toml`.
- **Global filters** in the sidebar: date range, ride category, ride purpose, distance range and trip type (same place / different places), plus a one-click **Reset** button.
- **KPI cards** that update with every filter: total rides, total distance, average distance (with median), business share, and average duration (with average speed).
- **Auto-generated insights**: peak hour, busiest day, top route and longest ride.
- **Cleaning log** that shows exactly how many rows were removed at each cleaning step.
- **Optional CSV upload** so the same dashboard works on any file with the same columns.
- **Downloads** for the filtered rides and a KPI summary.

---

## 📊 DASHBOARD MODULES

The dashboard has six sections, selected from the sidebar.

### 01. Executive Overview
- KPI cards
- Ride volume over time (daily with 7-day average, weekly, or monthly)
- Key insights (peak hour, busiest day, top route, longest ride)
- Rides by category and ride purpose mix
- Most recent rides

### 02. Ride Patterns
- Distance distribution
- Distance by ride category
- Average miles by purpose
- Ride length bands (0–2, 2–5, 5–10, 10–25, 25+ miles)
- Business vs Personal rides by month

### 03. Time Intelligence
- Rides by hour of day (peak hour highlighted)
- Rides by day of week (busiest day highlighted)
- Monthly trend of rides and total miles
- Morning / Afternoon / Evening / Night split
- Weekly activity heatmap (day × hour)

### 04. Locations & Routes
- Top pickup locations
- Top drop-off locations
- Most frequent routes, with an option to show only routes between different places

### 05. Data Quality
- Original vs clean row counts
- Step-by-step cleaning log
- Missing values by column
- Column-level quality report
- Dataset limitations

### 06. Data Explorer
- Search by pickup, drop-off or purpose
- Choose which columns to display
- CSV download of filtered rides and KPI summary

---

## 📈 VISUALIZATION SHOWCASE

| Visualization | Analytical Purpose |
|:---|:---|
| Line / Area Chart | Ride volume over time |
| Bar Chart | Category, location, hour and weekday comparison |
| Stacked Bar Chart | Business vs Personal rides per month |
| Donut Chart | Ride purpose and time-of-day mix |
| Histogram + Box Plot | Distance distribution |
| Box Plot | Distance comparison by category |
| Heatmap | Day and hour activity |
| Dual-axis Chart | Monthly rides and total miles |
| Progress-bar Table | Most frequent routes |

---

## 🧹 DATA PREPROCESSING

The raw file has 2,015 records. The dashboard cleans it as follows:

| Step | Rows removed | Rows remaining |
|:---|---:|---:|
| Original records | – | 2,015 |
| Exact duplicate rows | 15 | 2,000 |
| Unreadable start date or distance | 1 | 1,999 |
| Negative distance | 1 | 1,998 |
| Extreme distance (≥ 9,999 miles) | 1 | **1,997** |

Other preprocessing operations:

1. Date and time conversion (mixed formats supported).
2. Numeric conversion of distance.
3. Whitespace cleanup in text columns.
4. Missing category, purpose, pickup and drop-off values are **kept** and labelled `Unknown` or `Unspecified` instead of dropping the ride.
5. Invalid durations (negative or longer than 24 hours) are ignored in duration KPIs.
6. Derived features: hour, day of week, month, duration, time-of-day period, route, same-place flag and distance band.

The original data is never modified.

---

## 📁 PROJECT STRUCTURE

```text
Uber Ride History Data Cleaning Project/
│
├── .streamlit/
│   └── config.toml          # Dashboard theme
│
├── Dataset/
│   └── Uber_Drive.csv
│
├── app.py                   # Streamlit dashboard
│
├── requirements.txt
│
├── Uber_Ride_Project.ipynb  # Cleaning & EDA notebook
│
└── Readme.md
```

---

## 🚀 HOW TO RUN THE PROJECT

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd "Uber Ride History Data Cleaning Project"
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Launch the dashboard

```bash
streamlit run app.py
```

### Step 5: Access the application

Open the local URL shown in the terminal (usually `http://localhost:8501`).

If the dataset is not loaded automatically, upload `Uber_Drive.csv` from the dashboard sidebar.

> The folder name `.streamlit` must start with a dot, otherwise the theme is not applied.

---

## 📦 REQUIREMENTS

```text
streamlit>=1.50
pandas>=2.0
numpy>=1.24
plotly>=5.18
```

---

## ⚠️ DATASET LIMITATIONS

The supplied Uber ride history dataset does not contain fare, revenue, or customer ID information.

Therefore:
- Fare and revenue trend analysis are not supported.
- Customer-level analysis is not included.
- A trained predictive ride-demand forecasting model is not included in this version.
- Dashboard insights are descriptive and based only on the available ride records.
- Around 46% of rides have no recorded purpose, so purpose-based charts use only the rides where it is known.

---

## 💡 KEY LEARNING OUTCOMES

- Practical experience in data cleaning.
- Understanding real-world data quality issues.
- Exploratory data analysis using Pandas.
- Interactive data visualization using Plotly.
- Building web applications using Streamlit.
- Presenting analytical findings through dashboards.

---

## 👨‍💻 PROJECT INFORMATION

**Project Name:** Uber Ride History Analytics

**Project Type:** Data Science & Data Analytics

**Tools:** Python, Pandas, NumPy, Plotly, Streamlit

**Deliverables:** Jupyter Notebook, Dataset, Interactive Dashboard, Documentation.

---

<p align="center">
  <b>THANK YOU FOR VISITING THIS PROJECT!</b>
  <br>
  <i>Turning Data into Insights 📊</i>