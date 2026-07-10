"""Builds the standalone, self-contained HTML report/dashboard by
embedding the generated chart PNGs as base64 so the file works
offline with zero dependencies."""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS = os.path.join(BASE, "outputs", "charts")
OUT = os.path.join(BASE, "outputs", "dashboard.html")

def b64(name):
    with open(os.path.join(CHARTS, name + ".b64")) as f:
        return f.read()

charts = {
    "c1": b64("01_encounter_cases_disposal"),
    "c2": b64("02_india_custodial_deaths_trend"),
    "c3": b64("03_state_comparison_2021_22"),
    "c4": b64("04_mh_trend_decline"),
    "c5": b64("05_undertrial_population"),
}

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Deaths Involving Police in Maharashtra — Data Analytics Report</title>
<style>
  :root {{
    --paper: #F7F5F0;
    --ink: #1B1D22;
    --navy: #13294B;
    --red: #A63A32;
    --gold: #9C7A24;
    --rule: #cfc9ba;
    --muted: #5b5b52;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--paper); color: var(--ink);
    font-family: "Iowan Old Style","Georgia","Source Serif 4",serif;
    line-height: 1.55;
  }}
  .masthead {{
    border-bottom: 3px double var(--navy);
    padding: 38px 8vw 22px 8vw;
    background: linear-gradient(180deg, #fbfaf6 0%, var(--paper) 100%);
  }}
  .eyebrow {{
    font-family: "Helvetica Neue", Arial, sans-serif;
    letter-spacing: 0.18em; text-transform: uppercase;
    font-size: 11.5px; color: var(--red); font-weight: 700;
  }}
  h1 {{
    font-size: clamp(30px, 4vw, 46px); margin: 10px 0 6px 0;
    font-weight: 600; color: var(--navy); letter-spacing: -0.01em;
  }}
  .subhead {{ font-size: 16.5px; color: var(--muted); max-width: 780px; }}
  .meta-row {{
    display: flex; gap: 28px; margin-top: 18px; flex-wrap: wrap;
    font-family: "Helvetica Neue", Arial, sans-serif; font-size: 12px;
    color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em;
  }}
  main {{ max-width: 1080px; margin: 0 auto; padding: 40px 8vw 100px 8vw; }}
  .kpi-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 1px; background: var(--rule); border: 1px solid var(--rule);
    margin: 34px 0 48px 0;
  }}
  .kpi {{ background: var(--paper); padding: 22px 18px; }}
  .kpi .num {{
    font-size: 34px; font-weight: 700; color: var(--red);
    font-family: "Helvetica Neue", Arial, sans-serif; line-height: 1;
  }}
  .kpi .lbl {{
    font-family: "Helvetica Neue", Arial, sans-serif; font-size: 12px;
    color: var(--muted); margin-top: 8px; text-transform: uppercase;
    letter-spacing: 0.04em;
  }}
  section {{ margin: 56px 0; }}
  .section-num {{
    font-family: "Helvetica Neue", Arial, sans-serif; font-size: 12px;
    color: var(--gold); letter-spacing: 0.15em; font-weight: 700;
  }}
  h2 {{
    font-size: 25px; color: var(--navy); margin: 4px 0 16px 0;
    border-bottom: 1px solid var(--rule); padding-bottom: 10px; font-weight: 600;
  }}
  .finding {{
    border-left: 3px solid var(--red); padding: 4px 0 4px 18px; margin: 18px 0;
    color: var(--ink); font-size: 15.5px;
  }}
  figure {{ margin: 26px 0; }}
  figure img {{ width: 100%; border: 1px solid var(--rule); display:block; }}
  figcaption {{
    font-family: "Helvetica Neue", Arial, sans-serif; font-size: 12.5px;
    color: var(--muted); margin-top: 8px;
  }}
  table {{ width: 100%; border-collapse: collapse; margin: 18px 0; font-size: 14.5px; }}
  th, td {{ text-align: left; padding: 9px 12px; border-bottom: 1px solid var(--rule); }}
  th {{
    font-family: "Helvetica Neue", Arial, sans-serif; font-size: 11.5px;
    text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted);
    border-bottom: 2px solid var(--navy);
  }}
  .highlight-row td {{ font-weight: 700; color: var(--red); }}
  .caveat-box {{
    background: #fbf3e6; border: 1px solid #e8d3a6; padding: 20px 24px;
    font-size: 14.5px; margin: 20px 0;
    font-family: "Helvetica Neue", Arial, sans-serif;
  }}
  .caveat-box h3 {{ margin-top: 0; font-size: 14px; color: var(--gold); text-transform: uppercase; letter-spacing: 0.05em; }}
  .caveat-box li {{ margin-bottom: 8px; }}
  footer {{
    border-top: 3px double var(--navy); padding: 26px 8vw;
    font-family: "Helvetica Neue", Arial, sans-serif; font-size: 12px;
    color: var(--muted);
  }}
  a {{ color: var(--navy); }}
  .tag {{
    display:inline-block; font-family:"Helvetica Neue",Arial,sans-serif;
    font-size: 11px; padding: 2px 8px; border: 1px solid var(--rule);
    color: var(--muted); border-radius: 2px; margin-right:6px;
  }}
</style>
</head>
<body>

<div class="masthead">
  <div class="eyebrow">Public-Interest Data Analytics Briefing</div>
  <h1>Deaths Involving Police in Maharashtra</h1>
  <p class="subhead">A structured analysis of police-custody deaths, encounter cases, and firing-related deaths in Maharashtra (2016–2026), built entirely from Government of India parliamentary disclosures (NHRC / NCRB / MHA).</p>
  <div class="meta-row">
    <span>Coverage: FY2016-17 – FY2025-26 (partial)</span>
    <span>Geography: Maharashtra, with all-India comparison</span>
    <span>Primary sources: Rajya Sabha Q.2287 (2022) · Lok Sabha reply (Mar 2026) · NCRB</span>
  </div>
</div>

<main>

<div class="kpi-grid">
  <div class="kpi"><div class="num">100</div><div class="lbl">MH police-custody deaths, FY16-17&ndash;21-22 (highest of any state)</div></div>
  <div class="kpi"><div class="num">1st</div><div class="lbl">MH's national rank in police-custody deaths, FY2021-22 (30 deaths)</div></div>
  <div class="kpi"><div class="num">&minus;53%</div><div class="lbl">Change in MH custody deaths, FY21-22 &rarr; FY25-26 (partial)</div></div>
  <div class="kpi"><div class="num">0%</div><div class="lbl">Encounter-death case disposal rate, FY19-20 to FY21-22</div></div>
  <div class="kpi"><div class="num">32,438</div><div class="lbl">MH undertrial prisoners, Dec 2023 (3rd-highest in India)</div></div>
</div>

<section>
  <div class="section-num">01 &mdash; Encounter Deaths</div>
  <h2>Fewer Cases Registered, But Almost None Resolved</h2>
  <p>Between FY2016-17 and FY2021-22, Maharashtra registered 34 cases of "deaths in police encounter" with the NHRC. The volume of registrations fell sharply after FY2018-19 &mdash; but so did the rate at which cases were actually disposed of.</p>
  <figure>
    <img src="data:image/png;base64,{charts['c1']}" alt="Encounter cases registered vs disposed">
    <figcaption>Fig. 1 — Maharashtra encounter-death cases registered and their disposal rate, FY2016-17 to FY2021-22 (up to 10 Mar 2022). Source: Rajya Sabha Unstarred Q.2287, Annexure-I.</figcaption>
  </figure>
  <div class="finding"><strong>Finding:</strong> In FY2016-17 and FY2017-18, 100% of registered encounter-death cases were disposed of the same reporting window. From FY2019-20 onward, the disposal rate collapsed to 0% &mdash; every case registered in the three most recent years on record was still pending as of the reply date. This is consistent with a broader, well-documented pattern in Indian custodial-death oversight: registration is not the bottleneck, resolution is.</div>
</section>

<section>
  <div class="section-num">02 &mdash; National Context</div>
  <h2>India's Custodial Death Toll Has Plateaued, Not Fallen</h2>
  <figure>
    <img src="data:image/png;base64,{charts['c2']}" alt="India custodial deaths trend">
    <figcaption>Fig. 2 — Total police-custody deaths, all India, FY2021-22 to FY2025-26 (partial). Source: Lok Sabha reply, 24 Mar 2026.</figcaption>
  </figure>
  <div class="finding"><strong>Finding:</strong> After declining from 176 (FY21-22) to 140 (FY24-25), India's police-custody death count rose again to 170 in FY2025-26 (data only through 15 March, meaning the true full-year figure will likely be higher). The five-year national picture is one of persistence, not sustained reform.</div>
</section>

<section>
  <div class="section-num">03 &mdash; State Comparison</div>
  <h2>Maharashtra's Outlier Status</h2>
  <figure>
    <img src="data:image/png;base64,{charts['c3']}" alt="State comparison of custodial deaths FY2021-22">
    <figcaption>Fig. 3 — Police-custody deaths by state, FY2021-22. Maharashtra recorded more than any other state that year.</figcaption>
  </figure>
  <table>
    <tr><th>State</th><th>FY2021-22</th><th>FY2025-26 (partial)</th><th>5-yr total (ending ~FY21-22)</th></tr>
    <tr class="highlight-row"><td>Maharashtra</td><td>30</td><td>14</td><td>76</td></tr>
    <tr><td>Gujarat</td><td>24</td><td>14</td><td>80</td></tr>
    <tr><td>Bihar</td><td>10</td><td>19</td><td>38</td></tr>
    <tr><td>Rajasthan</td><td>9</td><td>18</td><td>&mdash;</td></tr>
    <tr><td>Uttar Pradesh</td><td>&mdash;</td><td>15</td><td>41</td></tr>
    <tr><td>Odisha</td><td>2</td><td>9</td><td>&mdash;</td></tr>
  </table>
  <div class="finding"><strong>Finding:</strong> Gujarat had the highest 5-year cumulative total (80), but Maharashtra was close behind (76) and had the single highest one-year total among all states in FY2021-22 (30). Odisha's custody deaths rose 350% (2 &rarr; 9) over the same period &mdash; the sharpest deterioration of any state, even though its absolute numbers remain far below Maharashtra's.</div>
</section>

<section>
  <div class="section-num">04 &mdash; Trajectory</div>
  <h2>The Sharpest Decline Nationally &mdash; With a Caveat</h2>
  <figure>
    <img src="data:image/png;base64,{charts['c4']}" alt="Maharashtra custody deaths trend decline">
    <figcaption>Fig. 4 — Maharashtra police-custody deaths, FY2021-22 (full year) vs FY2025-26 (partial, through 15 Mar 2026).</figcaption>
  </figure>
  <div class="finding"><strong>Finding:</strong> Of all states tracked in the March 2026 reply, Maharashtra recorded the largest absolute decline in police-custody deaths since FY2021-22 &mdash; down from 30 to 14 (&minus;53%). This is a genuinely positive signal, though it should be read cautiously: the FY2025-26 figure is a partial year (through 15 March), and the same government reply contains an internal inconsistency listing Maharashtra at 15 (not 14) in a separate summary paragraph &mdash; see caveats below.</div>
</section>

<section>
  <div class="section-num">05 &mdash; Structural Context</div>
  <h2>A Large Undertrial Population Raises the Stakes</h2>
  <figure>
    <img src="data:image/png;base64,{charts['c5']}" alt="Undertrial prisoner population by state">
    <figcaption>Fig. 5 — Undertrial prisoner population, top 3 states, as of 31 December 2023. Source: NCRB Prison Statistics via Lok Sabha reply.</figcaption>
  </figure>
  <div class="finding"><strong>Finding:</strong> Maharashtra holds India's third-largest undertrial prisoner population (32,438), behind only Uttar Pradesh and Bihar. A larger population held pre-trial mechanically increases exposure to custodial risk, and is an important denominator to keep in mind when comparing raw custody-death counts across states of very different sizes and incarceration volumes &mdash; a per-capita or per-10,000-undertrials rate would be a natural next step (see Limitations).</div>
</section>

<section>
  <div class="section-num">06 &mdash; Caveats</div>
  <h2>Data-Quality Notes</h2>
  <div class="caveat-box">
    <h3>Read this before citing any figure</h3>
    <ul>
      <li><strong>Overlapping reporting windows:</strong> "Last five years" totals differ depending on which year's parliamentary question they answer &mdash; Maharashtra's police-custody death total appears as both 76 (5-yr) and 100 (6-yr, 2016-22) in different official replies. Both are genuine, sourced figures for different periods.</li>
      <li><strong>Within-source inconsistency:</strong> The same 24 March 2026 reply lists Maharashtra's FY2025-26 (partial) figure as both 14 and 15 in different paragraphs. This report defaults to 14 (the more specifically attributed figure) and flags the discrepancy rather than silently picking one.</li>
      <li><strong>"Cases registered" is not the same as "confirmed unlawful deaths."</strong> NHRC figures for encounters/firing measure cases opened for inquiry, not verified findings of wrongdoing.</li>
      <li><strong>No public year-by-year Maharashtra-only series exists for FY2022-23 to FY2024-25</strong> at the time of writing. This project does not interpolate those years &mdash; they are simply absent from the charts.</li>
      <li><strong>Police custody vs. judicial custody</strong> are distinct legal categories; this report focuses on police custody and direct police action (encounters/firing) as the categories most directly attributable to police conduct.</li>
    </ul>
  </div>
</section>

<section>
  <div class="section-num">07 &mdash; Methodology</div>
  <h2>How This Report Was Built</h2>
  <p>All figures originate from Government of India parliamentary replies (Lok Sabha/Rajya Sabha Unstarred Questions), which in turn compile data supplied by the National Human Rights Commission (NHRC) and the National Crime Records Bureau (NCRB). No incident-level records, news-reported individual cases, or estimated/interpolated figures are included. Where a figure could not be verified from an official reply, it is left blank rather than approximated. Full citations are in <code>data/SOURCES.md</code>. Charts were produced with Python (pandas + matplotlib); see <code>scripts/analysis.py</code>.</p>
  <span class="tag">Python 3</span><span class="tag">pandas</span><span class="tag">matplotlib</span><span class="tag">Government primary sources only</span>
</section>

</main>

<footer>
  Deaths Involving Police in Maharashtra — Data Analytics Project · Compiled from Government of India (MHA/NHRC/NCRB) parliamentary disclosures · For methodology and full source list, see <code>data/SOURCES.md</code> and <code>README.md</code> in the project package. This is an independent analytical synthesis, not an official government publication.
</footer>

</body>
</html>
"""

with open(OUT, "w") as f:
    f.write(html)

print("Dashboard written to", OUT)
