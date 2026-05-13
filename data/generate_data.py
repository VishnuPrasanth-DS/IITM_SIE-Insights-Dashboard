"""
SIE Synthetic Data Generator
Generates all 7 CSV files needed for the dashboard.
Run once: python data/generate_data.py
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random, os

random.seed(42)
np.random.seed(42)

def rand_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

START = datetime(2022, 1, 1)
END   = datetime(2025, 12, 31)

domains  = ["AgriTech","EdTech","HealthTech","CleanEnergy","FinTech",
            "DeepTech","Robotics","SpaceTech","Sustainability","MedTech"]
stages   = ["Idea","Prototype","MVP","Scaling","Graduated"]
programs = ["CFI","Nirmaan","Both"]
colleges = ["IIT Madras","NIT Trichy","Anna Univ","IIT Bombay","VIT","BITS Pilani","IISc"]

# ── 1. TEAMS ──────────────────────────────────────────────────────
teams = []
for i in range(1, 121):
    prog   = random.choices(programs, weights=[45,45,10])[0]
    stage  = random.choices(stages,   weights=[20,30,25,15,10])[0]
    domain = random.choice(domains)
    formed = rand_date(START, datetime(2025, 6, 30))
    teams.append({
        "team_id":    f"T{i:03d}",
        "team_name":  f"Team_{domain[:4]}_{i:03d}",
        "program":    prog,
        "domain":     domain,
        "stage":      stage,
        "formed_date":formed.strftime("%Y-%m-%d"),
        "team_size":  random.randint(2, 8),
        "is_active":  int(random.random() > 0.12),
        "mentor_id":  f"M{random.randint(1,30):03d}",
        "college":    random.choice(colleges),
    })
df_teams = pd.DataFrame(teams)

# ── 2. STARTUPS ───────────────────────────────────────────────────
fund_stages   = ["Pre-Seed","Seed","Series A","Series B","Bootstrapped"]
startup_stati = ["Active","Exited","Pivoted","Shutdown"]
startups = []
grad_ids = df_teams[df_teams["stage"].isin(["MVP","Scaling","Graduated"])]["team_id"].tolist()
for i, tid in enumerate(grad_ids[:60], 1):
    row  = df_teams[df_teams["team_id"] == tid].iloc[0]
    fs   = random.choices(fund_stages, weights=[30,35,20,5,10])[0]
    raised = {"Pre-Seed": random.randint(5,25),  "Seed": random.randint(25,150),
              "Series A":  random.randint(200,800),"Series B": random.randint(800,3000),
              "Bootstrapped": 0}.get(fs, 0) * 100000
    startups.append({
        "startup_id":        f"S{i:03d}",
        "team_id":           tid,
        "startup_name":      f"{row['domain'][:5]}Tech_{i:03d}",
        "domain":            row["domain"],
        "funding_stage":     fs,
        "total_raised_inr":  raised,
        "employees":         random.randint(2, 50),
        "revenue_inr":       random.randint(0, 5000000),
        "status":            random.choices(startup_stati, weights=[70,10,15,5])[0],
        "founded_year":      random.randint(2020, 2025),
        "program_origin":    row["program"],
        "patents_filed":     random.randint(0, 4),
        "products_launched": random.randint(0, 3),
    })
df_startups = pd.DataFrame(startups)

# ── 3. EVENTS ─────────────────────────────────────────────────────
event_types = ["Hackathon","Workshop","Demo Day","Bootcamp","Summit","Conclave","Ideathon","Webinar"]
events = []
for i in range(1, 81):
    etype   = random.choice(event_types)
    edate   = rand_date(START, END)
    prog    = random.choices(["CFI","Nirmaan","SIE","Open"], weights=[30,30,25,15])[0]
    reg     = random.randint(50, 800)
    att     = int(reg * random.uniform(0.55, 0.95))
    budget  = random.randint(20000, 500000)
    spent   = int(budget * random.uniform(0.70, 1.05))
    sponsors= random.randint(0, 6)
    events.append({
        "event_id":            f"E{i:03d}",
        "event_name":          f"{prog} {etype} {edate.strftime('%b%Y')}",
        "event_type":          etype,
        "program":             prog,
        "event_date":          edate.strftime("%Y-%m-%d"),
        "registrations":       reg,
        "attendance":          att,
        "budget_inr":          budget,
        "actual_spend_inr":    min(spent, int(budget * 1.1)),
        "sponsors_count":      sponsors,
        "sponsor_revenue_inr": sponsors * random.randint(10000, 100000),
        "online_offline":      random.choice(["Online","Offline","Hybrid"]),
        "satisfaction_score":  round(random.uniform(3.2, 5.0), 1),
    })
df_events = pd.DataFrame(events)

# ── 4. FUNDING ────────────────────────────────────────────────────
csr_orgs = ["Tata Trusts","Infosys Foundation","Wipro CSR","HCL Foundation",
            "HDFC Bank Parivartan","Robert Bosch","JSW Foundation","Mahindra Rise",
            "Reliance Foundation","Google.org","Meta Social Impact"]
funding_records = []
for i in range(1, 61):
    year   = random.randint(2022, 2025)
    amount = random.randint(5, 100) * 100000
    util   = int(amount * random.uniform(0.60, 1.0))
    funding_records.append({
        "funding_id":      f"F{i:03d}",
        "donor_org":       random.choice(csr_orgs),
        "program":         random.choices(["CFI","Nirmaan","Events","Infrastructure"], weights=[35,35,20,10])[0],
        "year":            year,
        "amount_inr":      amount,
        "utilized_inr":    util,
        "utilization_pct": round(util / amount * 100, 1),
        "status":          random.choices(["Received","Pending","Utilized","Reporting"], weights=[40,20,30,10])[0],
        "purpose":         random.choice(["Infrastructure","Mentorship","Events","Equipment","Stipends","Research"]),
        "reporting_due":   rand_date(datetime(year,1,1), datetime(year,12,31)).strftime("%Y-%m-%d"),
    })
df_funding = pd.DataFrame(funding_records)

# ── 5. MENTORS ────────────────────────────────────────────────────
mentor_types = ["Industry Expert","Alumni","Faculty","Investor","Serial Entrepreneur"]
mentors = []
for i in range(1, 31):
    mentors.append({
        "mentor_id":           f"M{i:03d}",
        "mentor_name":         f"Mentor_{i:03d}",
        "mentor_type":         random.choice(mentor_types),
        "domain":              random.choice(domains),
        "sessions_conducted":  random.randint(2, 40),
        "teams_mentored":      random.randint(1, 10),
        "rating":              round(random.uniform(3.5, 5.0), 1),
        "active_since":        rand_date(START, datetime(2024,1,1)).strftime("%Y-%m-%d"),
        "availability":        random.choice(["Monthly","Bi-weekly","Weekly","On-demand"]),
        "nda_signed":          int(random.random() > 0.1),
        "compensation_type":   random.choice(["Pro-bono","Honorarium","Equity"]),
    })
df_mentors = pd.DataFrame(mentors)

# ── 6. MoUs ───────────────────────────────────────────────────────
mou_types = ["Industry Partner","Research Collab","Government Body","International Univ","NGO"]
mous = []
for i in range(1, 41):
    signed  = rand_date(START, datetime(2025, 6, 1))
    valid_m = random.randint(12, 48)
    expiry  = signed + timedelta(days=valid_m * 30)
    mous.append({
        "mou_id":             f"MOU{i:03d}",
        "partner_name":       f"Partner_{i:03d}",
        "partner_type":       random.choice(mou_types),
        "signed_date":        signed.strftime("%Y-%m-%d"),
        "expiry_date":        expiry.strftime("%Y-%m-%d"),
        "validity_months":    valid_m,
        "is_active":          int(expiry > datetime.now()),
        "purpose":            random.choice(["Joint Research","Student Exchange","Funding","Lab Access","Mentorship","Placement"]),
        "program":            random.choices(["CFI","Nirmaan","SIE"], weights=[40,35,25])[0],
        "deliverables_met":   random.randint(0, 5),
        "total_deliverables": random.randint(3, 8),
    })
df_mous = pd.DataFrame(mous)

# ── 7. KPI MONTHLY ────────────────────────────────────────────────
kpi_rows = []
for m in pd.date_range("2022-01", "2025-12", freq="MS"):
    for prog in ["CFI", "Nirmaan"]:
        kpi_rows.append({
            "month":                m.strftime("%Y-%m"),
            "program":              prog,
            "new_teams":            random.randint(1, 6),
            "active_teams":         random.randint(15, 55),
            "events_held":          random.randint(0, 3),
            "mentorship_sessions":  random.randint(3, 30),
            "funding_received_inr": random.randint(0, 2000000),
            "startups_graduated":   random.randint(0, 2),
            "website_hits":         random.randint(300, 5000),
            "social_media_reach":   random.randint(800, 20000),
        })
df_kpi = pd.DataFrame(kpi_rows)

# ── SAVE ALL AS CSV ───────────────────────────────────────────────
try:
    out = os.path.dirname(os.path.abspath(__file__))
except NameError:
    out = os.getcwd()   # fallback for Jupyter

tables = {
    "teams": df_teams, "startups": df_startups, "events": df_events,
    "funding": df_funding, "mentors": df_mentors, "mous": df_mous,
    "kpi_monthly": df_kpi,
}
for name, df in tables.items():
    path = os.path.join(out, f"{name}.csv")
    df.to_csv(path, index=False)
    print(f"   ✓ {name}.csv  ({len(df)} rows)")

print("\n✅ All 7 CSVs generated successfully!")
print(f"   Saved to → {out}")
