-- ============================================================
-- Australia's Energy Transition — BigQuery SQL Queries
-- Author: Karma Yangden
-- Dataset: australian-energy-statistics.energy_data.australian_generation
-- Data Source: Australian Energy Statistics Table O
-- ============================================================


-- ============================================================
-- QUERY 1: Full picture — all fuels all years
-- Purpose: Overview of complete generation mix across 35 years
-- ============================================================
SELECT Financial_Year, Black_Coal, Brown_Coal, Natural_Gas,
       Wind, Hydro, Large_Scale_Solar, Small_Scale_Solar,
       Total_Renewable, Total_Non_Renewable, Renewable_Pct
FROM `australian-energy-statistics.energy_data.australian_generation`
ORDER BY Year;


-- ============================================================
-- QUERY 2: Solar growth over time
-- Purpose: Track Australia's solar revolution from zero to
--          48,600 GWh — both rooftop and utility-scale
-- ============================================================
SELECT Financial_Year, Year,
       Large_Scale_Solar,
       Small_Scale_Solar,
       ROUND(Large_Scale_Solar + Small_Scale_Solar, 2) AS Total_Solar,
       ROUND((Large_Scale_Solar + Small_Scale_Solar) / Total * 100, 2) AS Solar_Pct
FROM `australian-energy-statistics.energy_data.australian_generation`
WHERE Large_Scale_Solar > 0
ORDER BY Year;


-- ============================================================
-- QUERY 3: Coal decline over time
-- Purpose: Track coal's fall from 78% to below 50%
-- ============================================================
SELECT Financial_Year, Year,
       ROUND(Black_Coal + Brown_Coal, 2) AS Total_Coal,
       ROUND((Black_Coal + Brown_Coal) / Total * 100, 2) AS Coal_Pct,
       Renewable_Pct
FROM `australian-energy-statistics.energy_data.australian_generation`
ORDER BY Year;


-- ============================================================
-- QUERY 4: When did renewables overtake coal?
-- Purpose: Find the crossover point between renewables and coal
-- ============================================================
SELECT Financial_Year, Year,
       ROUND(Black_Coal + Brown_Coal, 2) AS Total_Coal,
       ROUND((Black_Coal + Brown_Coal) / Total * 100, 2) AS Coal_Pct,
       Total_Renewable,
       Renewable_Pct,
       ROUND(Renewable_Pct - ((Black_Coal + Brown_Coal) / Total * 100), 2) AS Renewables_Lead
FROM `australian-energy-statistics.energy_data.australian_generation`
ORDER BY Year;


-- ============================================================
-- QUERY 5: Wind growth over time
-- Purpose: Track wind energy from zero to 31,000 GWh
-- ============================================================
SELECT Financial_Year, Year,
       Wind,
       ROUND(Wind / Total * 100, 2) AS Wind_Pct,
       Renewable_Pct
FROM `australian-energy-statistics.energy_data.australian_generation`
WHERE Wind > 0
ORDER BY Year;


-- ============================================================
-- QUERY 6: Latest 5 years summary
-- Purpose: Snapshot of Australia's current energy mix
-- ============================================================
SELECT Financial_Year,
       ROUND(Black_Coal + Brown_Coal, 2) AS Total_Coal,
       ROUND((Black_Coal + Brown_Coal) / Total * 100, 2) AS Coal_Pct,
       ROUND(Large_Scale_Solar + Small_Scale_Solar, 2) AS Total_Solar,
       ROUND((Large_Scale_Solar + Small_Scale_Solar) / Total * 100, 2) AS Solar_Pct,
       ROUND(Wind / Total * 100, 2) AS Wind_Pct,
       ROUND(Natural_Gas / Total * 100, 2) AS Gas_Pct,
       Renewable_Pct
FROM `australian-energy-statistics.energy_data.australian_generation`
ORDER BY Year DESC
LIMIT 5;
