# Data Sources & Provenance

This project relies **only** on figures traceable to Government of India
parliamentary replies (Lok Sabha / Rajya Sabha, sourced from NHRC and NCRB
data) and peer-reviewed / established secondary reporting on those replies.
No incident-level or estimated figures have been fabricated.

| # | Dataset | Primary Source | Link |
|---|---------|-----------------|------|
| 1 | Deaths in police encounters — cases registered/disposed/pending, State-wise, FY2016-17 to FY2021-22 | Rajya Sabha Unstarred Question No. 2287, answered 23 Mar 2022, Ministry of Home Affairs (data supplied by NHRC) | mha.gov.in/MHA1/Par2017/pdfs/par2022-pdfs/RS23032022/2287.pdf |
| 2 | Deaths in police firing — cases registered/disposed/pending, State-wise, FY2016-17 to FY2021-22 | Same as above (Annexure-II) | Same as above |
| 3 | India-wide police-custody deaths, FY2021-22 to FY2025-26 | Lok Sabha reply, 24 Mar 2026, MoS Home Affairs Nityanand Rai, reported by The Wire (25 Mar 2026) | thewire.in — "Custodial Deaths at 170 This Year, Accountability Nearly Absent: Govt Data" |
| 4 | Maharashtra police-custody deaths, FY2021-22 and FY2025-26 (partial) | Same Lok Sabha reply as above | Same as above |
| 5 | 5-year cumulative custodial deaths by state (ending ~2021-22) | Lok Sabha reply summarized by NextIAS / IASEXAM current-affairs digests, cross-referenced with NHRC figures | nextias.com/ca/current-affairs/16-02-2023/custodial-deaths |
| 6 | Maharashtra 6-year (2016-22) police-custody death cumulative total (100, highest nationally) | NHRC data via Lok Sabha reply, reported widely (e.g. Down To Earth / regional press coverage) | nhrc.nic.in/sites/default/files/2022-05-10.pdf and related press coverage |
| 7 | Undertrial prisoner population by state, as of 31 Dec 2023 | NCRB Prison Statistics India, via Lok Sabha reply reported by The Wire | Same as source #3 |

## Known data-quality caveats (disclosed, not hidden)

1. **Overlapping "last five years" windows.** Government replies to different
   Parliamentary questions, asked in different years, use different rolling
   5-year windows (e.g. "last 5 years" as of 2022 vs. as of 2026). This
   produces genuinely different totals for the same state (e.g. Maharashtra
   appears as both "76 over 5 years" and "100 over 6 years, 2016-22" in two
   separate official answers). Both figures are reproduced as given, with
   their originating question/date, rather than reconciled artificially.
2. **Within-source inconsistency.** The 25 March 2026 Wire report itself
   contains two slightly different figures for Maharashtra's FY2025-26
   (partial-year) custody deaths — 14 in one paragraph, 15 in another
   (grouped with Gujarat and Punjab). Both are recorded in
   `mh_custodial_deaths_known_points.csv` with the exact wording of each
   reference, and the analysis defaults to 14 (the more specific, singularly
   attributed figure) while flagging the discrepancy.
3. **"Cases registered" ≠ confirmed deaths.** NHRC figures on "deaths in
   police encounter/firing" refer to *cases registered* for inquiry, which
   is the standard unit of measurement used in these parliamentary replies.
   This is not necessarily identical to a verified fatality count after
   investigation — case disposal outcomes (see Chart 1) show how many were
   actually closed.
4. **No official Maharashtra-only year-by-year custodial death series for
   FY2022-23 through FY2024-25 was found in public replies at the time of
   writing.** This project does not interpolate or estimate these missing
   years — they are left blank rather than guessed.
5. **"Deaths in police custody" vs "deaths in judicial custody"** are
   distinct legal/administrative categories in Indian official statistics.
   This project focuses on **police custody and police action (encounters /
   firing)** specifically, since that is the category most directly
   attributable to police conduct rather than jail/prison administration.

Given these caveats, treat this project as a **structured, transparent
synthesis of official disclosures**, not a definitive incident-level
database. A true incident-level dataset would require RTI requests to
Maharashtra Police / State Human Rights Commission, or NCRB microdata not
publicly released at this granularity.
