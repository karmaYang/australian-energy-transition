# ============================================================
# Australia's Energy Transition — Data Analysis & Visualisation
# Author: Karma Yangden
# Data Source: Australian Energy Statistics Table O
#              Department of Climate Change, Energy, the
#              Environment and Water — Free public dataset
# Tools: Python, Pandas, Matplotlib
# ============================================================

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ── Colour Palette ─────────────────────────────────────────────────────────────
GREEN    = '#27AE60'
DARK     = '#2C3E50'
GRAY     = '#7F8C8D'
ORANGE   = '#E67E22'
BLUE     = '#3498DB'
TEAL     = '#1ABC9C'
YELLOW   = '#F1C40F'
RED      = '#E74C3C'

plt.rcParams.update({
    'font.family': 'sans-serif',
    'axes.facecolor': '#FAFAFA',
    'figure.facecolor': 'white',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.grid': True,
    'grid.color': '#E0E0E0',
    'grid.linewidth': 0.8,
})

# ── Load Data ──────────────────────────────────────────────────────────────────
print("Loading data...")
df = pd.read_csv('australia_energy_generation.csv')

# Add calculated columns
df['Total_Solar'] = df['Large_Scale_Solar'] + df['Small_Scale_Solar']
df['Total_Coal']  = df['Black_Coal'] + df['Brown_Coal']
df['Coal_Pct']    = (df['Total_Coal'] / df['Total'] * 100).round(2)

print(f"Loaded {len(df)} rows | {df['Financial_Year'].iloc[0]} to {df['Financial_Year'].iloc[-1]}")
print(f"Latest year renewable share: {df['Renewable_Pct'].iloc[-1]}%")
print(f"Latest year coal share: {df['Coal_Pct'].iloc[-1]}%")
print(f"Latest year solar total: {df['Total_Solar'].iloc[-1]:,.0f} GWh")

# ── Chart 1: 35-Year Energy Transition ────────────────────────────────────────
print("\nGenerating Chart 1: 35-year energy transition...")
fig, ax = plt.subplots(figsize=(14, 7))
ax.plot(df['Year'], df['NonRenewable_Pct'], color=DARK, linewidth=2.5,
        marker='o', markersize=4, label='Non-Renewable %')
ax.plot(df['Year'], df['Renewable_Pct'], color=GREEN, linewidth=2.5,
        marker='o', markersize=4, label='Renewable %')
ax.fill_between(df['Year'], df['NonRenewable_Pct'], alpha=0.15, color=DARK)
ax.fill_between(df['Year'], df['Renewable_Pct'], alpha=0.15, color=GREEN)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Share of Total Generation (%)', fontsize=12)
ax.set_title("Australia's Energy Transition: 35 Years of Change (1989-2024)",
             fontsize=15, fontweight='bold')
ax.legend(fontsize=11)
ax.set_ylim(0, 100)
plt.tight_layout()
plt.savefig('chart1_energy_transition.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: chart1_energy_transition.png")

# ── Chart 2: Solar Revolution ─────────────────────────────────────────────────
print("Generating Chart 2: Solar revolution...")
solar = df[df['Total_Solar'] > 0]
fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(solar['Year'], solar['Small_Scale_Solar'], color=YELLOW, alpha=0.9,
       label='Rooftop Solar (Small-scale)')
ax.bar(solar['Year'], solar['Large_Scale_Solar'], bottom=solar['Small_Scale_Solar'],
       color=RED, alpha=0.9, label='Solar Farms (Large-scale)')
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Generation (GWh)', fontsize=12)
ax.set_title("Australia's Solar Revolution — From Zero to 48,600 GWh (2010-2024)",
             fontsize=14, fontweight='bold')
ax.legend(fontsize=11)
ax.grid(True, color='#E0E0E0', axis='y')
plt.tight_layout()
plt.savefig('chart2_solar_growth.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: chart2_solar_growth.png")

# ── Chart 3: Coal Decline ─────────────────────────────────────────────────────
print("Generating Chart 3: Coal decline...")
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(df['Year'], df['Coal_Pct'], color=DARK, linewidth=2.5,
        marker='o', markersize=5)
ax.fill_between(df['Year'], df['Coal_Pct'], alpha=0.15, color=DARK)
ax.axhline(y=50, color='red', linestyle='--', linewidth=1.5,
           label='50% threshold — historic milestone crossed in 2023-24')
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Coal Share of Total Generation (%)', fontsize=12)
ax.set_title("Australia's Coal Generation — 35 Year Decline (1989-2024)",
             fontsize=14, fontweight='bold')
ax.legend(fontsize=10)
plt.tight_layout()
plt.savefig('chart3_coal_decline.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: chart3_coal_decline.png")

# ── Chart 4: Wind Growth ──────────────────────────────────────────────────────
print("Generating Chart 4: Wind growth...")
wind = df[df['Wind'] > 0]
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(wind['Year'], wind['Wind'], color=BLUE, linewidth=2.5,
        marker='o', markersize=5)
ax.fill_between(wind['Year'], wind['Wind'], alpha=0.15, color=BLUE)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Generation (GWh)', fontsize=12)
ax.set_title("Australia's Wind Energy Growth (1993-2024)",
             fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('chart4_wind_growth.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: chart4_wind_growth.png")

# ── Chart 5: Full Generation Mix Stacked ──────────────────────────────────────
print("Generating Chart 5: Full generation mix...")
fig, ax = plt.subplots(figsize=(14, 7))
ax.stackplot(df['Year'],
    df['Black_Coal'], df['Brown_Coal'], df['Natural_Gas'],
    df['Wind'], df['Hydro'], df['Large_Scale_Solar'], df['Small_Scale_Solar'],
    labels=['Black Coal', 'Brown Coal', 'Natural Gas',
            'Wind', 'Hydro', 'Large-scale Solar', 'Rooftop Solar'],
    colors=[DARK, GRAY, ORANGE, BLUE, TEAL, YELLOW, RED],
    alpha=0.85)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Generation (GWh)', fontsize=12)
ax.set_title("Australia's Electricity Generation Mix — 35 Years (1989-2024)",
             fontsize=14, fontweight='bold')
ax.legend(loc='upper left', fontsize=9)
plt.tight_layout()
plt.savefig('chart5_generation_mix.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: chart5_generation_mix.png")

# ── Chart 6: Renewables vs Coal Race ──────────────────────────────────────────
print("Generating Chart 6: Renewables vs Coal race...")
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(df['Year'], df['Renewable_Pct'], color=GREEN, linewidth=2.5,
        marker='o', markersize=5, label='Renewables %')
ax.plot(df['Year'], df['Coal_Pct'], color=DARK, linewidth=2.5,
        marker='o', markersize=5, label='Coal %')
ax.fill_between(df['Year'], df['Renewable_Pct'], df['Coal_Pct'],
                where=df['Renewable_Pct'] > df['Coal_Pct'],
                alpha=0.2, color=GREEN, label='Renewables ahead!')
ax.fill_between(df['Year'], df['Renewable_Pct'], df['Coal_Pct'],
                where=df['Renewable_Pct'] <= df['Coal_Pct'],
                alpha=0.1, color=DARK)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Share of Total Generation (%)', fontsize=12)
ax.set_title("Renewables vs Coal — The Great Energy Race (1989-2024)",
             fontsize=14, fontweight='bold')
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig('chart6_renewables_vs_coal.png', dpi=150, bbox_inches='tight')
plt.close()
print("Saved: chart6_renewables_vs_coal.png")

print("\n✅ All 6 charts generated successfully!")
print("Files saved: chart1 through chart6 as PNG images")
print("\nKey findings:")
print(f"  Coal share 1989: {df['Coal_Pct'].iloc[0]}% → 2024: {df['Coal_Pct'].iloc[-1]}%")
print(f"  Renewable share 1989: {df['Renewable_Pct'].iloc[0]}% → 2024: {df['Renewable_Pct'].iloc[-1]}%")
print(f"  Solar in 2024: {df['Total_Solar'].iloc[-1]:,.0f} GWh")
print(f"  Wind in 2024: {df['Wind'].iloc[-1]:,.0f} GWh")
