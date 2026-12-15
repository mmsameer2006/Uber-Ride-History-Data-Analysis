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

The **Uber Ride History Analytics Project** is an end-to-end data analytics project developed using Python and Streamlit.

This project focuses on exploring Uber ride history, cleaning raw data, identifying ride patterns, analyzing travel distances, understanding peak activity periods, and presenting meaningful insights through an interactive dashboard.

The project combines data preprocessing, exploratory data analysis (EDA), data visualization, and interactive analytics into one platform.

---

## 🎯 PROJECT OBJECTIVES

- Clean and preprocess raw Uber ride data.
- Identify missing values and duplicate records.
- Analyze ride categories and purposes.
- Understand daily and hourly ride patterns.
- Explore travel distance distributions.
- Analyze pickup and drop-off locations.
- Develop an interactive analytics dashboard.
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

## 📊 DASHBOARD MODULES

The interactive dashboard contains six analytical sections.

### 01. Executive Overview
- Total rides
- Total travel distance
- Average ride distance
- Business ride percentage
- Average ride duration
- Daily ride activity

### 02. Ride Patterns
- Distance distribution
- Distance by ride category
- Average miles by purpose
- Day vs Night ride analysis

### 03. Time Intelligence
- Hourly ride distribution
- Monthly ride trends
- Peak activity analysis
- Time-based ride patterns

### 04. Locations & Routes
- Pickup location analysis
- Drop-off location analysis
- Frequently travelled routes

### 05. Data Quality
- Missing value analysis
- Duplicate record identification
- Invalid distance checks
- Data quality overview

### 06. Data Explorer
- Interactive ride records
- Filtered dataset exploration
- CSV download functionality

---

## 📈 VISUALIZATION SHOWCASE

The project uses interactive Plotly visualizations to understand ride behaviour.

| Visualization | Analytical Purpose |
|:---|:---|
| Line Chart | Daily ride activity |
| Bar Chart | Ride category comparison |
| Pie Chart | Ride purpose distribution |
| Histogram | Distance distribution |
| Box Plot | Distance comparison |
| Violin Plot | Day and night distance patterns |
| Hourly Chart | Peak ride activity |
| Route Analysis | Pickup and drop-off patterns |

---

## 🧹 DATA PREPROCESSING

The following preprocessing operations are included:

1. Dataset loading and inspection.
2. Missing value identification.
3. Duplicate record removal.
4. Date and time conversion.
5. Numeric data conversion.
6. Invalid negative distance removal.
7. Extreme distance outlier identification and exclusion.
8. Categorical data standardization.
9. Feature creation for hour, day, month and ride duration.

---

## 📁 PROJECT STRUCTURE

```text
Uber Ride History Data Cleaning Project/
│
├── Dataset/
│   └── Uber_Drive.csv
│
├── app.py
│
├── requirements.txt
│
├── Uber_Ride_Project.ipynb
│
└── README.md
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

Open the local URL displayed in your terminal.

Upload `Uber_Drive.csv` through the dashboard sidebar if the dataset is not loaded automatically.

---

## 📦 REQUIREMENTS

```text
streamlit>=1.35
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
- Dashboard insights are descriptive and based on available ride records.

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
</p>