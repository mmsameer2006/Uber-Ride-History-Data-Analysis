<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Uber Ride History Analytics</title>
<style>
  :root { --bg:#f6f8fb; --card:#ffffff; --text:#1c2733; --muted:#5d6c7d; --line:#e1e7ef; --accent:#d8752e; --code:#eef2f7; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#080d16; --card:#101a29; --text:#e7edf6; --muted:#9eafc4; --line:#22324a; --accent:#f28b35; --code:#0a111c; }
  }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--text); font:16px/1.65 "DM Sans", system-ui, -apple-system, "Segoe UI", sans-serif; }
  .wrap { max-width: 900px; margin: 0 auto; padding: 32px 20px 60px; }
  header { text-align:center; padding: 20px 0 10px; }
  h1 { font-size: 2.2rem; margin: 0 0 6px; }
  h1 span { color: var(--accent); }
  .sub { color: var(--muted); margin: 0 0 14px; }
  .badges { display:flex; flex-wrap:wrap; gap:8px; justify-content:center; margin: 14px 0; }
  .badge { background:var(--card); border:1px solid var(--line); border-radius:999px; padding:4px 12px; font-size:.8rem; font-weight:600; }
  section { background:var(--card); border:1px solid var(--line); border-radius:14px; padding: 20px 24px; margin: 18px 0; }
  h2 { font-size:1.25rem; margin:0 0 12px; padding-bottom:8px; border-bottom:2px solid var(--accent); }
  h3 { font-size:1rem; margin:16px 0 4px; color:var(--accent); }
  ul { padding-left: 20px; margin: 6px 0; }
  li { margin: 3px 0; }
  table { width:100%; border-collapse:collapse; font-size:.92rem; }
  th, td { padding:8px 10px; border-bottom:1px solid var(--line); text-align:left; }
  th { color:var(--muted); font-size:.78rem; letter-spacing:.5px; text-transform:uppercase; }
  td.num, th.num { text-align:right; }
  .scroll { overflow-x:auto; }
  pre { background:var(--code); border:1px solid var(--line); border-radius:10px; padding:12px 14px; overflow-x:auto; font-size:.86rem; line-height:1.5; }
  code { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; }
  p code, li code { background:var(--code); padding:1px 6px; border-radius:5px; font-size:.86rem; }
  .flow { display:flex; flex-wrap:wrap; align-items:center; gap:8px; justify-content:center; }
  .step { background:var(--code); border:1px solid var(--line); border-radius:10px; padding:8px 12px; font-size:.88rem; font-weight:600; }
  .step.hl { background:var(--accent); border-color:var(--accent); color:#fff; }
  .arrow { color:var(--muted); }
  .note { border-left:4px solid var(--accent); background:var(--code); padding:10px 14px; border-radius:0 10px 10px 0; margin:12px 0; font-size:.92rem; }
  .shots { display:grid; grid-template-columns:repeat(auto-fit,minmax(300px,1fr)); gap:14px; }
  .shots figure { margin:0; }
  .shots img { width:100%; border:1px solid var(--line); border-radius:10px; display:block; background:var(--code); min-height:60px; }
  .shots figcaption { text-align:center; color:var(--muted); font-size:.85rem; margin-top:6px; }
  footer { text-align:center; color:var(--muted); margin-top:30px; }
</style>
</head>
<body>
<div class="wrap">

<header>
  <h1>🚘 <span>UBER</span> RIDE HISTORY ANALYTICS</h1>
  <p class="sub">An End-to-End Data Science &amp; Interactive Analytics Project</p>
  <div class="badges">
    <span class="badge">Python 3.10+</span>
    <span class="badge">Streamlit Dashboard</span>
    <span class="badge">Pandas</span>
    <span class="badge">Plotly</span>
  </div>
  <p class="sub"><b>Transforming Raw Uber Ride Data into Meaningful Insights</b></p>
</header>

<section>
  <h2>📌 Project Overview</h2>
  <p>The <b>Uber Ride History Analytics Project</b> is an end-to-end data analytics project built with Python and Streamlit.</p>
  <p>It covers cleaning raw ride records, exploring ride patterns, analysing travel distances, finding peak activity periods, and presenting the findings in an interactive dashboard.</p>
</section>

<section>
  <h2>🎯 Project Objectives</h2>
  <ul>
    <li>Clean and preprocess raw Uber ride data.</li>
    <li>Identify missing values and duplicate records.</li>
    <li>Analyze ride categories and purposes.</li>
    <li>Understand daily, weekly and hourly ride patterns.</li>
    <li>Explore travel distance distributions.</li>
    <li>Analyze pickup and drop-off locations and frequent routes.</li>
    <li>Build an interactive analytics dashboard with filters.</li>
    <li>Present findings through meaningful visualizations.</li>
  </ul>
</section>

<section>
  <h2>🛠️ Technologies Used</h2>
  <div class="scroll"><table>
    <tr><th>Technology</th><th>Purpose</th></tr>
    <tr><td>Python</td><td>Core programming</td></tr>
    <tr><td>Pandas</td><td>Data cleaning and manipulation</td></tr>
    <tr><td>NumPy</td><td>Numerical operations</td></tr>
    <tr><td>Plotly</td><td>Interactive visualizations</td></tr>
    <tr><td>Streamlit</td><td>Web dashboard</td></tr>
    <tr><td>Jupyter Notebook</td><td>Exploratory data analysis</td></tr>
  </table></div>
</section>

<section>
  <h2>🔄 Project Workflow</h2>
  <div class="flow">
    <span class="step">📂 Raw Dataset</span><span class="arrow">→</span>
    <span class="step">🔍 Inspection</span><span class="arrow">→</span>
    <span class="step">🧹 Cleaning</span><span class="arrow">→</span>
    <span class="step">📊 EDA</span><span class="arrow">→</span>
    <span class="step">📈 Visualization</span><span class="arrow">→</span>
    <span class="step hl">💻 Streamlit Dashboard</span><span class="arrow">→</span>
    <span class="step">💡 Insights</span>
  </div>
</section>

<section>
  <h2>✨ Dashboard Highlights</h2>
  <ul>
    <li><b>Dark theme</b> with an orange accent, configured through <code>.streamlit/config.toml</code>.</li>
    <li><b>Global filters</b>: date range, ride category, ride purpose, distance range and trip type, plus a one-click <b>Reset</b> button.</li>
    <li><b>KPI cards</b> that update with every filter: total rides, total distance, average distance (with median), business share, average duration (with average speed).</li>
    <li><b>Auto-generated insights</b>: peak hour, busiest day, top route and longest ride.</li>
    <li><b>Cleaning log</b> showing how many rows were removed at each step.</li>
    <li><b>Optional CSV upload</b> to run the dashboard on any file with the same columns.</li>
    <li><b>Downloads</b> for filtered rides and a KPI summary.</li>
  </ul>
</section>

<section>
  <h2>🖼️ Screenshots</h2>
  <div class="shots">
    <figure><img src="screenshots/overview.png" alt="Executive Overview"><figcaption>Executive Overview</figcaption></figure>
    <figure><img src="screenshots/time_intelligence.png" alt="Time Intelligence"><figcaption>Time Intelligence</figcaption></figure>
    <figure><img src="screenshots/locations.png" alt="Locations and Routes"><figcaption>Locations &amp; Routes</figcaption></figure>
    <figure><img src="screenshots/data_quality.png" alt="Data Quality"><figcaption>Data Quality</figcaption></figure>
  </div>
</section>

<section>
  <h2>📊 Dashboard Modules</h2>
  <h3>01. Executive Overview</h3>
  <ul><li>KPI cards</li><li>Ride volume over time (daily with 7-day average, weekly or monthly)</li><li>Key insights</li><li>Rides by category and purpose mix</li><li>Most recent rides</li></ul>
  <h3>02. Ride Patterns</h3>
  <ul><li>Distance distribution and distance by category</li><li>Average miles by purpose</li><li>Ride length bands (0–2, 2–5, 5–10, 10–25, 25+ miles)</li><li>Business vs Personal rides by month</li></ul>
  <h3>03. Time Intelligence</h3>
  <ul><li>Rides by hour and by day of week (peaks highlighted)</li><li>Monthly trend of rides and total miles</li><li>Morning / Afternoon / Evening / Night split</li><li>Weekly activity heatmap (day × hour)</li></ul>
  <h3>04. Locations &amp; Routes</h3>
  <ul><li>Top pickup and drop-off locations</li><li>Most frequent routes, with an option to show only routes between different places</li></ul>
  <h3>05. Data Quality</h3>
  <ul><li>Original vs clean row counts</li><li>Step-by-step cleaning log</li><li>Missing values by column and column-level report</li><li>Dataset limitations</li></ul>
  <h3>06. Data Explorer</h3>
  <ul><li>Search by pickup, drop-off or purpose</li><li>Choose which columns to display</li><li>CSV download of filtered rides and KPI summary</li></ul>
</section>

<section>
  <h2>📈 Visualization Showcase</h2>
  <div class="scroll"><table>
    <tr><th>Visualization</th><th>Analytical Purpose</th></tr>
    <tr><td>Line / Area Chart</td><td>Ride volume over time</td></tr>
    <tr><td>Bar Chart</td><td>Category, location, hour and weekday comparison</td></tr>
    <tr><td>Stacked Bar Chart</td><td>Business vs Personal rides per month</td></tr>
    <tr><td>Donut Chart</td><td>Ride purpose and time-of-day mix</td></tr>
    <tr><td>Histogram + Box Plot</td><td>Distance distribution</td></tr>
    <tr><td>Heatmap</td><td>Day and hour activity</td></tr>
    <tr><td>Dual-axis Chart</td><td>Monthly rides and total miles</td></tr>
    <tr><td>Progress-bar Table</td><td>Most frequent routes</td></tr>
  </table></div>
</section>

<section>
  <h2>🧹 Data Preprocessing</h2>
  <p>The raw file has 2,015 records. The dashboard cleans it as follows:</p>
  <div class="scroll"><table>
    <tr><th>Step</th><th class="num">Rows removed</th><th class="num">Rows remaining</th></tr>
    <tr><td>Original records</td><td class="num">–</td><td class="num">2,015</td></tr>
    <tr><td>Exact duplicate rows</td><td class="num">15</td><td class="num">2,000</td></tr>
    <tr><td>Unreadable start date or distance</td><td class="num">1</td><td class="num">1,999</td></tr>
    <tr><td>Negative distance</td><td class="num">1</td><td class="num">1,998</td></tr>
    <tr><td>Extreme distance (≥ 9,999 miles)</td><td class="num">1</td><td class="num"><b>1,997</b></td></tr>
  </table></div>
  <ul>
    <li>Date and time conversion (mixed formats supported) and numeric conversion of distance.</li>
    <li>Whitespace cleanup in text columns.</li>
    <li>Missing category, purpose, pickup and drop-off values are kept and labelled <code>Unknown</code> or <code>Unspecified</code>.</li>
    <li>Invalid durations (negative or longer than 24 hours) are ignored in duration KPIs.</li>
    <li>Derived features: hour, day, month, duration, period, route, same-place flag, distance band.</li>
  </ul>
  <p>The original data is never modified.</p>
</section>

<section>
  <h2>📁 Project Structure</h2>
<pre><code>Uber Ride History Data Cleaning Project/
│
├── .streamlit/
│   └── config.toml          # Dashboard theme
│
├── Dataset/
│   └── Uber_Drive.csv
│
├── screenshots/             # Dashboard images
├── app.py                   # Streamlit dashboard
├── requirements.txt
├── Uber_Ride_Project.ipynb  # Cleaning &amp; EDA notebook
└── Readme.md</code></pre>
</section>

<section>
  <h2>🚀 How to Run the Project</h2>
  <h3>Step 1: Clone the repository</h3>
<pre><code>git clone YOUR_GITHUB_REPOSITORY_URL</code></pre>
  <h3>Step 2: Navigate to the project folder</h3>
<pre><code>cd "Uber Ride History Data Cleaning Project"</code></pre>
  <h3>Step 3: Install dependencies</h3>
<pre><code>pip install -r requirements.txt</code></pre>
  <h3>Step 4: Launch the dashboard</h3>
<pre><code>streamlit run app.py</code></pre>
  <h3>Step 5: Open the app</h3>
  <p>Open the local URL shown in the terminal (usually <code>http://localhost:8501</code>). If the dataset is not loaded automatically, upload <code>Uber_Drive.csv</code> from the sidebar.</p>
  <div class="note">The folder name <code>.streamlit</code> must start with a dot, otherwise the theme is not applied.</div>
</section>

<section>
  <h2>📦 Requirements</h2>
<pre><code>streamlit&gt;=1.50
pandas&gt;=2.0
numpy&gt;=1.24
plotly&gt;=5.18</code></pre>
</section>

<section>
  <h2>⚠️ Dataset Limitations</h2>
  <p>The supplied dataset does not contain fare, revenue, or customer ID information. Therefore:</p>
  <ul>
    <li>Fare and revenue trend analysis are not supported.</li>
    <li>Customer-level analysis is not included.</li>
    <li>No trained ride-demand forecasting model is included in this version.</li>
    <li>Dashboard insights are descriptive and based only on the available ride records.</li>
    <li>Around 46% of rides have no recorded purpose, so purpose-based charts use only rides where it is known.</li>
  </ul>
</section>

<section>
  <h2>💡 Key Learning Outcomes</h2>
  <ul>
    <li>Practical experience in data cleaning.</li>
    <li>Understanding real-world data quality issues.</li>
    <li>Exploratory data analysis using Pandas.</li>
    <li>Interactive data visualization using Plotly.</li>
    <li>Building web applications using Streamlit.</li>
    <li>Presenting analytical findings through dashboards.</li>
  </ul>
</section>

<section>
  <h2>👨‍💻 Project Information</h2>
  <p><b>Project Name:</b> Uber Ride History Analytics<br>
     <b>Project Type:</b> Data Science &amp; Data Analytics<br>
     <b>Tools:</b> Python, Pandas, NumPy, Plotly, Streamlit<br>
     <b>Deliverables:</b> Jupyter Notebook, Dataset, Interactive Dashboard, Documentation</p>
</section>

<footer>
  <b>THANK YOU FOR VISITING THIS PROJECT!</b><br><i>Turning Data into Insights 📊</i>
</footer>

</div>
</body>
</html>