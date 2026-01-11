import pandas as pd

# Load data

df = pd.read_csv("../data/sales.csv")

# Create total sales column
df["total_sales"] = df["quantity"] * df["price"]

# Total revenue
total_revenue = df["total_sales"].sum()

# Average sales
average_sales = df["total_sales"].mean()

# Top selling product
top_product = df.groupby("product")["quantity"].sum().idxmax()

print("Total Revenue:", total_revenue)
print("Average Sale Value:", average_sales)
print("Top Selling Product:", top_product)
