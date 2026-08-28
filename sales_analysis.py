import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

print("\n--- SALES DATA OVERVIEW ---")
print(df.head())
print("\nMissing values:\n", df.isnull().sum())

print("\nTotal Revenue:", df["Revenue"].sum())
print("Total Units Sold:", df["Quantity"].sum())

product_sales = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
region_sales = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
monthly_sales = df.groupby(df["Date"].dt.to_period("M"))["Revenue"].sum()

print("\nRevenue by Product:\n", product_sales)
print("\nRevenue by Region:\n", region_sales)
print("\nMonthly Revenue:\n", monthly_sales)

# Product revenue chart
product_sales.plot(kind="bar", title="Revenue by Product")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("revenue_by_product.png")
plt.show()

# Monthly revenue chart
monthly_sales.plot(kind="line", marker="o", title="Monthly Revenue Trend")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.show()
