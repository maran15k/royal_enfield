import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# 1️⃣ Load Data
# =====================================================
df = pd.read_csv(r"C:\Users\maran\Downloads\Royal_Enfield_Customer_Data-2-csv.csv")

# =====================================================
# 2️⃣ Compute Top 10 for Each Category
# =====================================================
top_10_customers = df.groupby('CustomerID')['OrderQty'].sum().sort_values(ascending=False).head(10)
top_10_products = df.groupby('ProductID')['OrderQty'].sum().sort_values(ascending=False).head(10)
top_10_sales_details = df.groupby('SalesOrderDetailID')['OrderQty'].sum().sort_values(ascending=False).head(10)
top_10_sales_orders = df.groupby('SalesOrderID')['OrderQty'].sum().sort_values(ascending=False).head(10)

# =====================================================
# 3️⃣ Visualization Setup
# =====================================================
sns.set_style("whitegrid")
fig, axs = plt.subplots(2, 2, figsize=(16, 9))
fig.suptitle('Top 10 Analysis by Order Quantity — 4 Chart Types', fontsize=20, weight='bold')

# -----------------------------------------------------
# Chart 1: Bar Chart — Top 10 Customers
# -----------------------------------------------------
sns.barplot(
    x=top_10_customers.index.astype(str),
    y=top_10_customers.values,
    palette="Blues_d",
    ax=axs[0, 0]
)
axs[0, 0].set_title('Top 10 Customers by OrderQty (Bar Chart)')
axs[0, 0].set_xlabel('CustomerID')
axs[0, 0].set_ylabel('Total OrderQty')
axs[0, 0].tick_params(axis='x', rotation=45)

# -----------------------------------------------------
# Chart 2: Line Chart — Top 10 Products
# -----------------------------------------------------
axs[0, 1].plot(
    top_10_products.index.astype(str),
    top_10_products.values,
    marker='o',
    color='green',
    linewidth=2
)
axs[0, 1].set_title('Top 10 Products by OrderQty (Line Chart)')
axs[0, 1].set_xlabel('ProductID')
axs[0, 1].set_ylabel('Total OrderQty')
axs[0, 1].tick_params(axis='x', rotation=45)
axs[0, 1].grid(True)

# -----------------------------------------------------
# Chart 3: Pie Chart — Top 10 Sales Order Details
# -----------------------------------------------------
axs[1, 0].pie(
    top_10_sales_details.values,
    labels=top_10_sales_details.index.astype(str),
    autopct='%1.1f%%',
    startangle=140,
    colors=sns.color_palette('Oranges', len(top_10_sales_details))
)
axs[1, 0].set_title('Top 10 Sales Order Details by OrderQty (Pie Chart)')

# -----------------------------------------------------
# Chart 4: Horizontal Bar Chart — Top 10 Sales Orders
# -----------------------------------------------------
sns.barplot(
    y=top_10_sales_orders.index.astype(str),
    x=top_10_sales_orders.values,
    palette="Purples_d",
    ax=axs[1, 1],
    orient='h'
)
axs[1, 1].set_title('Top 10 Sales Orders by OrderQty (Horizontal Bar)')
axs[1, 1].set_xlabel('Total OrderQty')
axs[1, 1].set_ylabel('SalesOrderID')

# -----------------------------------------------------
# Final Layout
# -----------------------------------------------------
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
