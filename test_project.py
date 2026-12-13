
import pandas as pd

df = pd.read_csv("sales.csv")

# 1. Dataset test
assert not df.empty
print("Dataset test passed")

# 2. Missing values test
assert not df.isnull().values.any()
print("Missing values test passed")

# 3. Duplicate Order ID test
assert df["Order_ID"].is_unique
print("Order ID test passed")

# 4. Revenue calculation test
df["Revenue"] = df["Quantity"] * df["Price"]
assert (df["Revenue"] >= 0).all()
print("Revenue test passed")

# 5. Total revenue test
assert df["Revenue"].sum() == 370900
print("Total revenue test passed")

# 6. Total orders test
assert df["Order_ID"].nunique() == 10
print("Total orders test passed")

# 7. Average revenue test
assert df["Revenue"].mean() == 37090
print("Average revenue test passed")

# 8. City sales test
city_sales = df.groupby("City")["Revenue"].sum()
assert city_sales.sum() == 370900
print("City sales test passed")

# 9. Monthly sales test
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month
monthly_sales = df.groupby("Month")["Revenue"].sum()
assert monthly_sales.sum() == 370900
print("Monthly sales test passed")

# 10. Product sales test
product_sales = df.groupby("Product")["Revenue"].sum()
assert product_sales.sum() == 370900
print("Product sales test passed")

# 11. Best product test
best_product = df.groupby("Product")["Quantity"].sum().idxmax()
assert best_product == "Mouse"
print("Best product test passed")

print("\nALL TESTS PASSED SUCCESSFULLY!")
