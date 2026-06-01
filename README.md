# ⚡ Australia's Energy Transition — 35 Years of Data (1989–2024)

**Tools:** Python · Pandas · Matplotlib · SQL · Google BigQuery  
**Data Source:** Australian Energy Statistics Table O — Department of Climate Change, Energy, the Environment and Water  
**Dataset:** 35 years of electricity generation by fuel type · Financial years 1989-90 to 2023-24  
**Author:** Karma Yangden · Perth, WA · [LinkedIn](https://www.linkedin.com/in/karma-yangden-480658289/)

---

## 📌 Project Overview

Australia's electricity generation has undergone a dramatic transformation over the past 35 years — from a coal-dominated system to one increasingly powered by renewables. This project analyses official Australian government data to track and visualise this transition.

**Key questions answered:**
- How has Australia's electricity generation mix changed since 1989?
- When did the renewable energy revolution actually begin?
- How fast is solar growing — and where did it come from?
- When will renewables overtake coal as Australia's largest energy source?
- How does WA compare to the national picture?

---

## 🔍 Key Findings

| Metric | 1989-90 | 2023-24 | Change |
|---|---|---|---|
| Coal share | 78.3% | 46.0% | ↓ 32 points |
| Renewables share | 10.1% | 35.0% | ↑ 25 points |
| Solar generation | 0 GWh | 48,600 GWh | ↑ from zero |
| Wind generation | 0 GWh | 30,992 GWh | ↑ from zero |
| Total generation | 153,210 GWh | 279,709 GWh | ↑ 83% |

---

## 📊 Charts & Analysis

| # | Chart | Key Finding |
|---|---|---|
| 1 | 35-year energy transition | Renewables flat for 25 years, then exploded from 2015 |
| 2 | Solar revolution | Zero to 48,600 GWh in 14 years |
| 3 | Coal's historic decline | Dropped below 50% for first time ever in 2023-24 |
| 4 | Wind energy growth | Nearly tripled in the last decade |
| 5 | Complete generation mix | Full stacked view of all fuel types 1989-2024 |
| 6 | Renewables vs Coal race | Gap closing — crossover expected by ~2028-2030 |

---

## 🗂️ Dataset

Downloaded free from the Australian Government:
👉 https://www.energy.gov.au/publications/australian-energy-statistics-table-o-electricity-generation-fuel-type-2023-24-and-2024

| Column | Description |
|---|---|
| `Financial_Year` | e.g. 2023-24 |
| `Black_Coal` | Black coal generation (GWh) |
| `Brown_Coal` | Brown coal generation (GWh) |
| `Natural_Gas` | Natural gas generation (GWh) |
| `Wind` | Wind generation (GWh) |
| `Large_Scale_Solar` | Utility-scale solar farms (GWh) |
| `Small_Scale_Solar` | Rooftop solar panels (GWh) |
| `Total_Renewable` | All renewables combined (GWh) |
| `Renewable_Pct` | Renewables as % of total generation |

---

## 📁 Repository Structure

```
australian-energy-transition/
│
├── australia_energy_analysis.py      ← Python visualisation script
├── australia_energy_bigquery.sql     ← BigQuery SQL queries
├── australia_energy_generation.csv   ← Cleaned dataset
└── README.md                         ← Project overview (this file)
```

---

## 💡 Key Insights

**1. The 2015 inflection point**
For 25 years (1989-2014) Australia's energy mix barely changed. Around 2015, solar costs crashed by over 90% and the renewable revolution began in earnest.

**2. Solar is the star**
Growing from zero to 17% of generation in just 14 years, solar — both rooftop and utility-scale — has been the single biggest driver of change.

**3. Coal below 50% — a historic milestone**
Coal dropped below 50% of generation in 2023-24 for the first time in Australian history.

**4. The crossover is coming**
At current rates, renewables will overtake coal as Australia's largest generation source by approximately 2028-2030.

**5. WA has unique opportunities**
With gas still at 59% of WA generation and abundant solar and wind resources, Western Australia has significant potential to accelerate its transition — supported by investment in the Reserve Capacity Mechanism and battery storage.

---

## 🛠️ How to Run

1. Download the dataset from the Australian Government link above
2. Run `australia_energy_analysis.py` (requires pandas, matplotlib)
3. BigQuery queries in `australia_energy_bigquery.sql`

---

## 🔗 Full Report

Complete data analysis report with 6 visualisations available on LinkedIn:  
👉 [View on LinkedIn](https://www.linkedin.com/in/karma-yangden-480658289/)
🔗 [View Looker Studio Dashboard](https://datastudio.google.com/reporting/cdb83f78-6ad6-47f5-867b-3445365d6060)
---

*This project was completed as part of my data analytics portfolio using official Australian Government data.*
