"""
Week 1 - Data Loading & First Inspection
Sales Forecasting Project
"""

import pandas as pd
import numpy as np

# ── 1. LOAD DATA ──────────────────────────────────────────────
df = pd.read_csv('data/raw/sales_data.csv', parse_dates=['date'])
print("=" * 50)
print("STEP 1: DATA LOADED")
print("=" * 50)
print(f"Shape        : {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Date range   : {df['date'].min().date()} → {df['date'].max().date()}")
print(f"Total days   : {(df['date'].max() - df['date'].min()).days + 1}")
print()

# ── 2. FIRST LOOK ─────────────────────────────────────────────
print("=" * 50)
print("STEP 2: FIRST 5 ROWS")
print("=" * 50)
print(df.head().to_string())
print()

# ── 3. DATA TYPES ─────────────────────────────────────────────
print("=" * 50)
print("STEP 3: COLUMN TYPES")
print("=" * 50)
print(df.dtypes)
print()

# ── 4. MISSING VALUES ─────────────────────────────────────────
print("=" * 50)
print("STEP 4: MISSING VALUES")
print("=" * 50)
missing = df.isnull().sum()
print(missing)
print(f"\n✅ No missing values!" if missing.sum() == 0 else f"\n⚠️  Found {missing.sum()} missing values")
print()

# ── 5. SUMMARY STATISTICS ─────────────────────────────────────
print("=" * 50)
print("STEP 5: SUMMARY STATISTICS")
print("=" * 50)
print(df[['sales', 'orders', 'profit']].describe().round(2).to_string())
print()

# ── 6. CATEGORY BREAKDOWN ─────────────────────────────────────
print("=" * 50)
print("STEP 6: SALES BY CATEGORY")
print("=" * 50)
cat_summary = df.groupby('category')['sales'].agg(['sum', 'mean', 'count'])
cat_summary.columns = ['Total Sales', 'Avg Daily Sales', 'Days']
cat_summary['Total Sales'] = cat_summary['Total Sales'].map('${:,.0f}'.format)
cat_summary['Avg Daily Sales'] = cat_summary['Avg Daily Sales'].map('${:,.0f}'.format)
print(cat_summary.to_string())
print()

# ── 7. MONTHLY AGGREGATION ────────────────────────────────────
print("=" * 50)
print("STEP 7: MONTHLY TOTALS (sample)")
print("=" * 50)
df['year_month'] = df['date'].dt.to_period('M')
monthly = df.groupby('year_month')['sales'].sum().reset_index()
monthly.columns = ['Month', 'Total Sales']
monthly['Total Sales'] = monthly['Total Sales'].map('${:,.0f}'.format)
print(monthly.tail(12).to_string(index=False))
print()

# ── 8. SAVE PROCESSED DATA ────────────────────────────────────
monthly_df = df.groupby(df['date'].dt.to_period('M')).agg({
    'sales': 'sum',
    'orders': 'sum',
    'profit': 'sum'
}).reset_index()
monthly_df['date'] = monthly_df['date'].dt.to_timestamp()
monthly_df.to_csv('data/processed/monthly_sales.csv', index=False)

print("=" * 50)
print("✅ WEEK 1 COMPLETE!")
print("=" * 50)
print("Files saved:")
print("  • data/raw/sales_data.csv         (1,095 daily rows)")
print("  • data/processed/monthly_sales.csv (36 monthly rows)")
print("\nNext step: Week 2 — Exploratory Data Analysis (EDA)")
