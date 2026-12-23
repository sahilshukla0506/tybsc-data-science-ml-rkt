import sys
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

csv_path = sys.argv[1] if len(sys.argv) > 1 else "superstore.csv"
df = pd.read_csv(csv_path, encoding="latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# 1. Yearly Sales Trend
df.groupby(df["Order Date"].dt.year)["Sales"].sum().plot(kind="line", marker="o", title="Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.show()

# 2. Total Sales by Category
plt.figure(figsize=(6, 4))
sns.barplot(x=df["Category"], y=df["Sales"], estimator=sum, errorbar=None)
plt.title("Total Sales by Category")
plt.xticks(rotation=45)
plt.show()

# 3. Profit vs Sales Scatter Plot
plt.figure(figsize=(6, 4))
sns.scatterplot(x=df["Sales"], y=df["Profit"], alpha=0.5)
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()
