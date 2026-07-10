# ==========================================================
# CodeAlpha Internship - Task 2
# Unemployment Analysis with Python
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------
file_path = "Unemployment in India.csv"

df = pd.read_csv(file_path)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("=" * 60)
print("UNEMPLOYMENT ANALYSIS WITH PYTHON")
print("=" * 60)

# -----------------------------
# Display Dataset Information
# -----------------------------
print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# Data Cleaning
# -----------------------------
df = df.dropna()

print("\nDataset Shape After Cleaning:")
print(df.shape)

# -----------------------------
# Basic Statistics
# -----------------------------
print("\nStatistical Summary:")
print(df.describe())

# -----------------------------
# Average Unemployment by Region
# -----------------------------
avg_region = (
    df.groupby("Region")["Estimated Unemployment Rate (%)"]
      .mean()
      .sort_values(ascending=False)
)

print("\nAverage Unemployment Rate by Region:")
print(avg_region)

# -----------------------------
# Top 10 Regions
# -----------------------------
print("\nTop 10 Regions with Highest Average Unemployment:")
print(avg_region.head(10))

# -----------------------------
# Bar Chart
# -----------------------------
plt.figure(figsize=(14,6))

avg_region.plot(kind="bar")

plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=90)

plt.tight_layout()
plt.show()

# -----------------------------
# Pie Chart (Top 10 Regions)
# -----------------------------
plt.figure(figsize=(8,8))

avg_region.head(10).plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Top 10 Regions by Average Unemployment Rate")

plt.tight_layout()
plt.show()

# -----------------------------
# Insights
# -----------------------------
highest_region = avg_region.idxmax()
lowest_region = avg_region.idxmin()

print("\n" + "="*60)
print("PROJECT INSIGHTS")
print("="*60)

print(f"\nHighest Average Unemployment Region : {highest_region}")
print(f"Lowest Average Unemployment Region  : {lowest_region}")

print(f"\nHighest Rate : {avg_region.max():.2f}%")
print(f"Lowest Rate  : {avg_region.min():.2f}%")

print("\nConclusion:")
print("• Unemployment rates differ across regions of India.")
print("• Some regions consistently experience higher unemployment.")
print("• Data analysis and visualization help identify these patterns.")
print("• Such insights can assist policymakers in targeting employment initiatives.")

print("\nProject Completed Successfully!")