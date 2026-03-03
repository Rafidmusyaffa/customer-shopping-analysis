import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("customer_shopping_data.csv")

df['invoice_date'] = pd.to_datetime(df['invoice_date'], dayfirst=True)
df['total_sales'] = df['quantity'] * df['price']



# Chart 1: Sales by Category

category_sales = df.groupby("category")["total_sales"].sum().sort_values(ascending=False)

plt.figure()
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()
plt.close()


# Chart 2: Sales by Mall

mall_sales = df.groupby("shopping_mall")["total_sales"].sum().sort_values(ascending=False)

plt.figure()
mall_sales.plot(kind="bar")
plt.title("Total Sales by Shopping Mall")
plt.xlabel("Mall")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("mall_sales.png")
plt.show()
plt.close()



# Chart 3: Sales by Gender

gender_sales = df.groupby("gender")["total_sales"].sum()

plt.figure()
gender_sales.plot(kind="bar")
plt.title("Spending by Gender")
plt.xlabel("Gender")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("gender_sales.png")
plt.show()
plt.close()


print("All charts created successfully!")