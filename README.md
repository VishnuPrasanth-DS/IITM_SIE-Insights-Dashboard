# 🎓 SIE Data & Insights Dashboard
### IIT Madras — School of Innovation & Entrepreneurship
> Portfolio project for the **Data & Insights Manager** role · Advt. ICSR/PR/Advt.75/2026  
> Built by **Vishnu Prasanth G K**

---

## 📁 Project Structure

```
sie-insights-dashboard/
│
├── app.py                    ← Streamlit dashboard (main file)
├── requirements.txt          ← All Python dependencies
├── .gitignore
├── README.md
│
└── data/
    ├── generate_data.py      ← Run this FIRST to create CSV files
    ├── teams.csv             ← Generated automatically
    ├── startups.csv
    ├── events.csv
    ├── funding.csv
    ├── mentors.csv
    ├── mous.csv
    └── kpi_monthly.csv
```

---

## ⚡ Setup in VS Code (Step-by-Step)

### Step 1 — Open the project
```
File → Open Folder → select the sie-insights-dashboard folder
```

### Step 2 — Open the integrated terminal
```
Terminal → New Terminal   (or press Ctrl + ` )
```

### Step 3 — Create a virtual environment
```bash
python -m venv venv
```

### Step 4 — Activate the virtual environment
```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```
You will see `(venv)` appear at the start of the terminal prompt.

### Step 5 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 6 — Generate the CSV data files
```bash
python data/generate_data.py
```
You should see:
```
✓ teams.csv  (120 rows)
✓ startups.csv  (43 rows)
...
✅ All 7 CSVs generated successfully!
```

### Step 7 — Run the Streamlit app
```bash
streamlit run app.py
```
Your browser opens automatically at **http://localhost:8501** 🎉

---

## 📊 Dashboard Tabs

| Tab | What It Shows |
|-----|---------------|
| 📊 Program Overview | CFI & Nirmaan team pipeline, stage & domain breakdown |
| 🚀 Startup Impact | Funding raised, jobs created, patents, startup status |
| 💰 CSR & Funding | Donor analysis, utilization %, overdue grant flags |
| 🎯 Events & Outreach | Event type effectiveness, attendance, satisfaction |
| 🤝 Mentorship & MoUs | Mentor ratings, MoU health, delivery risk |
| 📈 KPI Trends | Monthly time-series, rolling averages, social reach |

---

## 🐙 Push to GitHub

```bash
git init
git add .
git commit -m "feat: SIE Data & Insights Dashboard — IIT Madras portfolio"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/sie-insights-dashboard.git
git push -u origin main
```

---

## ☁️ Deploy on Streamlit Cloud (Free)

1. Push the repo to GitHub (public)
2. Go to → [share.streamlit.io](https://share.streamlit.io)
3. Click **New app** → select your repo → set main file to `app.py`
4. Click **Deploy**

> The CSVs are already committed in `data/` so no database setup is needed on the cloud.

---

## 🛠️ Tech Stack

- **Python** · pandas · numpy
- **Streamlit** — dashboard framework
- **Plotly** — interactive charts
- **CSV files** — zero-infrastructure data layer (no SQL needed)

---

*IIT Madras SIE | Data & Insights Manager Portfolio · Vishnu Prasanth G K*
