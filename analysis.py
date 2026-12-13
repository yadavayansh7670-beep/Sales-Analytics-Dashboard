import pandas as pd
import numpy as np
df = pd.read_csv("sales.csv")
df.head(4)
print(df["Order_ID"].count())
df["Revenue"]=df["Quantity"]*df["Price"]
print(df["Revenue"].sum())
print(df["Revenue"].max())
print(df["Revenue"].mean())
print(df.groupby("City")["Revenue"].sum())
df["Date"]=pd.to_datetime(df["Date"])
df["Month"]=df["Date"].dt.month
print(df.groupby("Month")["Revenue"].sum())
print(df.groupby("City")["Revenue"].max().idxmax())
print(df.groupby("Product")["Quantity"].sum().idxmax())
print(df.groupby("Category")["Revenue"].max().idxmax())