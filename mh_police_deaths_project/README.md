# Deaths Involving Police in Maharashtra — Data Analytics Project

A fully sourced, ready-to-run data analytics project examining deaths in
police custody, police encounters, and police firing in Maharashtra, set
against national (all-India) trends — built entirely from **Government of
India parliamentary disclosures** (NHRC / NCRB data tabled in Lok Sabha and
Rajya Sabha), not estimates or scraped news aggregation.

> ⚠️ **Subject matter note.** This project analyzes official statistics on a
> sensitive human-rights and public-policy topic. All figures are drawn from
> named government sources (see `data/SOURCES.md`), and known data-quality
> limitations are disclosed explicitly rather than smoothed over — treat
> this as a transparent public-interest briefing, not a definitive
> incident-level forensic database.

---

## Project structure

```
mh_police_deaths_project/
├── README.md                    ← you are here
├── data/
│   ├── mh_encounter_firing_cases.csv         # MH, FY16-17–FY21-22, RS Q.2287
│   ├── mh_custodial_deaths_known_points.csv  # MH custody-death data points, multiple replies
│   ├── india_custodial_deaths_trend.csv      # All-India, FY21-22–FY25-26
│   ├── state_comparison_custodial_deaths.csv # Cross-state comparison
│   └── SOURCES.md                            # Full citations + data-quality caveats
├── scripts/
│   ├── analysis.py               # Cleans data, computes stats, generates all charts
│   └── build_dashboard.py        # Builds the standalone HTML report
├── outputs/
│   ├── charts/                   # 5 PNG charts (300dpi-ready, 160dpi export)
│   ├── summary_statistics.csv    # Headline numbers used in the report
│   └── dashboard.html            # ⭐ Self-contained interactive-style report (open in any browser)
└── report/
    └── INSIGHTS_REPORT.md        # Full written analysis with findings & recommendations
```

## Quick start

```bash
# 1. Install dependencies
pip install pandas matplotlib --break-system-packages

# 2. Regenerate all charts + summary stats from the source CSVs
python3 scripts/analysis.py

# 3. Rebuild the standalone HTML report (embeds charts as base64 — works offline)
python3 scripts/build_dashboard.py

# 4. Open the report
open outputs/dashboard.html      # macOS
# or just double-click outputs/dashboard.html
```

No API keys, no internet connection, and no paid services are required —
everything runs locally on the bundled CSVs.

## What's in the analysis

| # | Question | Chart |
|---|----------|-------|
| 1 | How many "deaths in police encounter" cases has Maharashtra registered, and how many were actually resolved? | `01_encounter_cases_disposal.png` |
| 2 | Is India's police-custody death toll rising or falling nationally? | `02_india_custodial_deaths_trend.png` |
| 3 | How does Maharashtra compare to other states? | `03_state_comparison_2021_22.png` |
| 4 | Has Maharashtra's custody-death count improved over time? | `04_mh_trend_decline.png` |
| 5 | Why does Maharashtra's undertrial population matter for this analysis? | `05_undertrial_population.png` |

## Headline findings (details in `report/INSIGHTS_REPORT.md`)

1. **Maharashtra recorded 100 police-custody deaths between FY2016-17 and
   FY2021-22 — the highest cumulative total of any Indian state** over that
   window, per NHRC data tabled in Parliament.
2. **Case disposal, not case registration, is the bottleneck.** Maharashtra's
   encounter-death case disposal rate fell from 100% (FY2016-17/17-18) to
   0% (FY2019-20 through FY2021-22) — every recent case remained pending as
   of the last available reply.
3. **The most recent data (FY2025-26, partial) shows Maharashtra's
   custody-death count falling faster than any other major state** — down
   53% from its FY2021-22 level — though this is a partial year and the
   same official reply contains a small internal inconsistency (14 vs. 15)
   that is disclosed rather than hidden.
4. **Nationally, custodial deaths have not shown a sustained downward
   trend** — after falling from 176 to 140 (FY21-22 to FY24-25), the
   all-India count rose again to 170 in FY2025-26 (partial year).
5. Maharashtra's **large undertrial prisoner population (32,438, 3rd-highest
   nationally)** is important context: absolute custody-death counts should
   ultimately be read alongside custody volume, not in isolation — this
   project flags that as the natural next analytical step.

## Extending this project

- **Rate normalization:** compute custody deaths *per 10,000 undertrials* or
  *per lakh population* rather than raw counts, once complete denominators
  are compiled.
- **District-level drill-down:** NHRC/NCRB do not publish district-wise
  custodial-death data (confirmed in the March 2026 Lok Sabha reply) — a
  district-level view would require RTI requests to the Maharashtra State
  Human Rights Commission or Maharashtra Police.
- **Cause-of-death classification:** NCRB's Prison Statistics volumes break
  deaths into natural/unnatural/suicide/illness categories nationally; a
  Maharashtra-specific breakdown could be added if sourced.
- **Interactive filtering:** the `dashboard.html` is currently a static
  report; it could be converted to a Plotly Dash or Streamlit app for
  live filtering by year/state if that's useful for your use case.

## Data integrity commitment

Every number in this project traces to a named, dated government source.
Where official data was incomplete, gaps are left as gaps (see
`data/SOURCES.md` §"Known data-quality caveats") rather than filled with
estimates. This is intentional: for a topic like custodial deaths, false
precision is worse than a visible gap.
