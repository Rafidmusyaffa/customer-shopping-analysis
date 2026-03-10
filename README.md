# 📊 Customer Shopping Behavior Analysis

##  Project Overview
This project explores customer shopping behavior using Python to uncover sales trends, customer preferences, and spending patterns across different shopping malls and product categories.

The goal of this analysis is to transform raw transaction data into meaningful insights that can support business decision-making such as inventory planning, marketing strategy, and customer targeting.

This project is part of my **Data Analytics Portfolio**.

---

##  Dataset
- **Source:** Kaggle – Customer Shopping Dataset  
- **Link:** https://www.kaggle.com/datasets/mehmettahiraslan/customer-shopping-dataset
- **Format:** CSV
- **Data Type:** Transaction-level customer purchase data

The dataset contains information such as:
- Invoice Date
- Product Category
- Quantity Purchased
- Price
- Customer Gender
- Shopping Mall Location

---

##  Tools & Technologies
The analysis was conducted using the following tools:

- **Python**
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **VS Code** – Development environment
- **Git & GitHub** – Version control and project hosting

---

##  Data Processing & Preparation
Several preprocessing steps were performed before the analysis:

- Loaded the dataset using **Pandas**
- Checked and handled missing values
- Converted date columns into **datetime format**
- Created a new feature: **Total Sales = Quantity × Price**
- Performed basic data exploration and descriptive statistics
- Verified data consistency

These steps ensured that the dataset was clean and ready for analysis.

---

##  Analysis Performed

The following analytical questions were explored:

✔ Which product categories generate the highest sales?  
✔ Which shopping malls generate the most revenue?  
✔ How does spending differ between male and female customers?  
✔ What overall patterns can be observed in the data?

---

##  Data Visualizations

### 1️⃣ Total Sales by Product Category
This chart shows which product categories generate the highest revenue.

![Sales by Category](category_sales.png)

---

### 2️⃣ Total Sales by Shopping Mall
This visualization highlights which shopping malls generate the most sales.

![Sales by Mall](mall_sales.png)

---

### 3️⃣ Customer Spending by Gender
This chart compares spending behavior between male and female customers.

![Spending by Gender](gender_sales.png)

---

## 💡 Key Insights

From the analysis, several insights were discovered:

- **Clothing** is the highest-selling product category.
- **Shoes** and **Technology** follow as the second and third highest categories.
- Certain shopping malls contribute significantly more revenue than others.
- Customer spending patterns vary between **male and female shoppers**.

These insights could help businesses improve:
- Inventory management
- Marketing strategies
- Product placement
- Targeted promotions

---

## ▶️ How to Run This Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Rafidmusyaffa/customer-shopping-analysis.git