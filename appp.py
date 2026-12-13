from flask import Flask,render_template
import pandas as pd
import numpy as np
appp=Flask(__name__)
@appp.route("/")
def home():
    df=pd.read_csv("sales.csv")
    df["Revenue"] = df["Quantity"] * df["Price"]
    total_revenue=df["Revenue"].sum()
    total_orders=df["Order_ID"].count()
    average_revenue=df["Revenue"].mean()
    city_sales = df.groupby("City")["Revenue"].sum()

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.month

    monthly_sales = df.groupby("Month")["Revenue"].sum()
    sales_table = df.to_html(index=False)
    product_sales = df.groupby("Product")["Revenue"].sum()
    best_product = df.groupby("Product")["Quantity"].sum().idxmax()
    total_orders = df["Order_ID"].nunique()

    return render_template("index.html",
                           city_sales=city_sales.to_dict(),
                           monthly_sales=monthly_sales.to_dict(),
                           sales_table=sales_table,
                           product_sales=product_sales.to_dict(),
                           revenue=total_revenue,
                           total_orders = df["Order_ID"].nunique(),
                           best_product=best_product,
                           Orders=total_orders,
                           average=average_revenue)
if __name__=="__main__":
    appp.run(debug=True)
