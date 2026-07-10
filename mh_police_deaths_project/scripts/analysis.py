"""
Deaths Involving Police in Maharashtra — Analysis Script
==========================================================
Generates all charts and the summary statistics table used in the
project report. Run:  python3 scripts/analysis.py

Data sources (see /data/SOURCES.md for full citations):
- Rajya Sabha Unstarred Q. 2287 (23 Mar 2022), MHA/NHRC
- Lok Sabha reply, 24 Mar 2026, MHA/NHRC (via The Wire, 25 Mar 2026)
- NCRB Crime in India / Prison Statistics India
- Wikipedia "Custodial deaths in India" (secondary aggregator, cross-checked)
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
CHARTS = os.path.join(BASE, "outputs", "charts")
os.makedirs(CHARTS, exist_ok=True)

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "font.size": 11,
    "axes.edgecolor": "#444444",
    "axes.labelcolor": "#222222",
    "text.color": "#222222",
    "xtick.color": "#333333",
    "ytick.color": "#333333",
    "axes.grid": True,
    "grid.color": "#e5e5e5",
    "grid.linewidth": 0.7,
    "font.family": "DejaVu Sans",
})

NAVY = "#13294B"
RED = "#C0392B"
GOLD = "#D4A017"
GREY = "#7f8c8d"
TEAL = "#1B6C7A"

# 1. Encounter / firing cases — Maharashtra, FY16-17 to FY21-22
enc = pd.read_csv(os.path.join(DATA, "mh_encounter_firing_cases.csv"))
enc["disposal_rate_pct"] = (enc["encounter_cases_disposed"] / enc["cases_registered_deaths_in_encounter"] * 100).round(1)

fig, ax1 = plt.subplots(figsize=(9, 5.2))
years = enc["financial_year"]
x = range(len(years))
bars = ax1.bar(x, enc["cases_registered_deaths_in_encounter"], color=NAVY, width=0.55, label="Encounter-death cases registered")
ax1.set_ylabel("Cases registered (deaths in police encounter)", color=NAVY)
ax1.set_xticks(list(x))
ax1.set_xticklabels(years, rotation=20, ha="right")
ax1.set_title("Maharashtra: Deaths in Police Encounters — Cases Registered vs Disposed\n(FY2016-17 to FY2021-22, NHRC data via Rajya Sabha Q.2287)", fontsize=12, fontweight="bold", pad=14)

for i, v in enumerate(enc["cases_registered_deaths_in_encounter"]):
    ax1.text(i, v + 0.2, str(v), ha="center", fontsize=9, color=NAVY, fontweight="bold")

ax2 = ax1.twinx()
ax2.plot(x, enc["disposal_rate_pct"], color=RED, marker="o", linewidth=2.2, label="Disposal rate (%)")
ax2.set_ylabel("Cases disposed (%)", color=RED)
ax2.set_ylim(-5, 110)
for i, v in enumerate(enc["disposal_rate_pct"]):
    ax2.text(i, v + 4, f"{v:.0f}%", ha="center", fontsize=9, color=RED, fontweight="bold")

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right", frameon=False)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "01_encounter_cases_disposal.png"), dpi=160)
plt.close()

# 2. India national custodial death trend, FY21-22 to FY25-26india = pd.read_csv(os.path.join(DATA, "india_custodial_deaths_trend.csv"))
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(india["financial_year"], india["india_total_police_custody_deaths"], color=NAVY, marker="o", linewidth=2.5)
ax.fill_between(range(len(india)), india["india_total_police_custody_deaths"], color=NAVY, alpha=0.08)
for i, v in enumerate(india["india_total_police_custody_deaths"]):
    ax.text(i, v + 3, str(v), ha="center", fontsize=10, fontweight="bold", color=NAVY)
ax.set_title("India: Total Police-Custody Deaths, All States/UTs\n(FY2021-22 to FY2025-26, MHA/NHRC data tabled in Lok Sabha, Mar 2026)", fontsize=12, fontweight="bold", pad=14)
ax.set_ylabel("Deaths in police custody (count)")
ax.set_ylim(0, 200)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "02_india_custodial_deaths_trend.png"), dpi=160)
plt.close()

# 3. State comparison — police custody deaths (two snapshot years)
st = pd.read_csv(os.path.join(DATA, "state_comparison_custodial_deaths.csv"))
st_sorted = st.dropna(subset=["police_custody_deaths_2021_22"]).sort_values("police_custody_deaths_2021_22", ascending=True)

fig, ax = plt.subplots(figsize=(9, 5.5))
y = range(len(st_sorted))
ax.barh(y, st_sorted["police_custody_deaths_2021_22"], color=[RED if s == "Maharashtra" else GREY for s in st_sorted["state"]], height=0.55)
ax.set_yticks(list(y))
ax.set_yticklabels(st_sorted["state"])
ax.set_xlabel("Police-custody deaths, FY2021-22")
ax.set_title("Maharashtra Topped All States in Police-Custody Deaths, FY2021-22\n(NHRC data via Lok Sabha/Rajya Sabha replies)", fontsize=12, fontweight="bold", pad=14)
for i, v in enumerate(st_sorted["police_custody_deaths_2021_22"]):
    ax.text(v + 0.3, i, str(int(v)), va="center", fontsize=9, fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "03_state_comparison_2021_22.png"), dpi=160)
plt.close()

# 4. Maharashtra trajectory: FY21-22 vs FY25-26 (partial) + India comparison
fig, ax = plt.subplots(figsize=(8, 5.2))
labels = ["FY2021-22\n(full year)", "FY2025-26\n(up to 15 Mar, partial)"]
mh_vals = [30, 14]
bars = ax.bar(labels, mh_vals, color=[RED, TEAL], width=0.45)
for i, v in enumerate(mh_vals):
    ax.text(i, v + 0.5, str(v), ha="center", fontsize=12, fontweight="bold")
pct_change = (mh_vals[1]-mh_vals[0])/mh_vals[0]*100
ax.set_title(f"Maharashtra Police-Custody Deaths: Largest Decline of Any State\n({pct_change:.0f}% change, FY2021-22 → FY2025-26 partial)", fontsize=12, fontweight="bold", pad=14)
ax.set_ylabel("Deaths in police custody")
ax.set_ylim(0, 36)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "04_mh_trend_decline.png"), dpi=160)
plt.close()

# 5. Undertrial population context (why custody numbers matter)
fig, ax = plt.subplots(figsize=(8, 5))
ut_states = ["Uttar Pradesh", "Bihar", "Maharashtra"]
ut_vals = [73491, 46529, 32438]
bars = ax.bar(ut_states, ut_vals, color=[GREY, GREY, RED], width=0.5)
for i, v in enumerate(ut_vals):
    ax.text(i, v + 800, f"{v:,}", ha="center", fontsize=10, fontweight="bold")
ax.set_title("Undertrial Prisoner Population (as of 31 Dec 2023)\nMaharashtra Has India's 3rd-Largest Undertrial Population", fontsize=12, fontweight="bold", pad=14)
ax.set_ylabel("Number of undertrial prisoners")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "05_undertrial_population.png"), dpi=160)
plt.close()

# Summary stats table -> CSV for the report
summary = pd.DataFrame({
    "Metric": [
        "MH encounter-death cases registered, FY16-17 to FY21-22 (total)",
        "MH encounter-case disposal rate, FY16-17/17-18 (early years)",
        "MH encounter-case disposal rate, FY19-20 to FY21-22 (recent years)",
        "MH police-custody deaths, FY2016-17 to FY2021-22 (6-yr cumulative)",
        "MH police-custody deaths, FY2021-22 (national rank)",
        "MH police-custody deaths, FY2025-26 (partial, up to 15 Mar)",
        "MH police-custody deaths change, FY21-22 -> FY25-26 (partial)",
        "India total police-custody deaths, FY2025-26 (partial, up to 15 Mar)",
        "MH undertrial prisoners, as of 31 Dec 2023 (national rank)",
    ],
    "Value": [
        int(enc["cases_registered_deaths_in_encounter"].sum()),
        "100%",
        "0%",
        100,
        "1st (highest) among all states",
        14,
        "-53% (steepest decline of any major state)",
        170,
        "3rd highest (32,438)",
    ]
})
summary.to_csv(os.path.join(BASE, "outputs", "summary_statistics.csv"), index=False)

print("All charts and summary statistics generated successfully.")
print(summary.to_string(index=False))
