# Tableau — Healthcare Access & Provider Performance Dashboard

**Business problem:** Operations leaders need one view of patient access (new-patient wait), no-shows, satisfaction and quality, by clinic, specialty and provider — to spot access bottlenecks and focus improvement efforts.

> Inspired by healthcare KPI / provider-performance reporting. **All data is synthetic** (`generate_data.py`, seed 7). No real patient or provider data.

## Data
| File | Rows | Notes |
|---|---|---|
| `data/dim_provider.csv` | 96 | specialty, clinic, FTE, experience |
| `data/dim_clinic.csv` | 8 | region, city, lat/long for maps |
| `data/fact_provider_monthly.csv` | 2,304 | 96 providers × 24 months (Jan-2024 → Dec-2025) |

## KPIs defined (single semantic definition per metric)
- **New-patient wait (days)** — visit-weighted average to avoid averaging-of-averages
- **No-show rate** — visit-weighted
- **Patient satisfaction (1-5)** — visit-weighted, 3-month rolling
- **Diabetes A1c control rate** — Primary Care + Endocrinology only
- **Referral completion rate**

## Included
`calculated_fields.md` (LODs, table calcs, parameters) · `build_guide.md` (sheet-by-sheet) · `data/`

## Skills demonstrated
Tableau data modelling & joins · LOD expressions · table calculations · parameters · dashboard actions · KPI governance · design for decision-making. (At eBay this skill set was used to lead conversion of 500+ legacy Crystal Reports into Tableau.)

## Published dashboard
_Add your Tableau Public URL here after publishing._
