from matplotlib.ticker import FuncFormatter
import pandas as pd

file_path = "data/Pakistan Largest Ecommerce Dataset.csv"

df = pd.read_csv(file_path)

print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nCompletely Empty Rows:")
print(df.isna().all(axis=1).sum())

print("\nCompletely Empty Columns:")
print(df.columns[df.isna().all()].tolist())

print("\nLast 10 Rows:")
print(df.tail(10))
# Remove completely empty rows
df_cleaned = df.dropna(how="all")

# Remove completely empty columns
df_cleaned = df_cleaned.dropna(axis=1, how="all")

print("\nOriginal Dataset Shape:")
print(df.shape)

print("\nCleaned Dataset Shape:")
print(df_cleaned.shape)

print("\nCleaned Column Names:")
print(df_cleaned.columns.tolist())
print("\nMissing Values After Cleaning:")
print(df_cleaned.isnull().sum())

print("\nTotal Missing Values:")
print(df_cleaned.isnull().sum().sum())

# Calculate missing values percentage

missing_percentage = (df_cleaned.isnull().sum() / len(df_cleaned)) * 100

print("\nMissing Values Percentage:")
print(missing_percentage[missing_percentage > 0].round(4))

# Calculate missing values percentage

missing_percentage = (df_cleaned.isnull().sum() / len(df_cleaned)) * 100

print("\nMissing Values Percentage:")
print(missing_percentage[missing_percentage > 0].round(4))

# Check duplicate records

duplicate_count = df_cleaned.duplicated().sum()

print("\nDuplicate Records:")
print(duplicate_count)
# Check data types

print("\nColumn Data Types:")
print(df_cleaned.dtypes)
# Statistical Summary of Numerical Columns

print("\nNumerical Data Summary:")
print(df_cleaned.describe())
# Analyze categorical columns

print("\nOrder Status Counts:")
print(df_cleaned["status"].value_counts())

print("\nProduct Categories:")
print(df_cleaned["category_name_1"].value_counts())

print("\nPayment Methods:")
print(df_cleaned["payment_method"].value_counts())

df_cleaned["category_name_1"].value_counts().head(5)

# Top 5 Product Categories

top_categories = df_cleaned["category_name_1"].value_counts().head(5)

print("\nTop 5 Product Categories:")
print(top_categories)

# Category-wise Total Revenue

category_revenue = df_cleaned.groupby("category_name_1")["grand_total"].sum()

print("\nCategory-wise Total Revenue:")
print(category_revenue.sort_values(ascending=False))

category_average = df_cleaned.groupby("category_name_1")["grand_total"].mean()

print("\nCategory-wise Average:")

print(category_average.sort_values(ascending=False))
# Check order records
total_orders = df_cleaned["increment_id"].nunique()

print("\nTotal Unique Orders:")
print(total_orders)

# Check products per order
products_per_order = df_cleaned.groupby("increment_id")["item_id"].count()

print("\nProducts Per Order Summary:")
print(products_per_order.describe())
# Check grand_total for multiple products in same order

order_total_check = df_cleaned.groupby("increment_id")["grand_total"].nunique()

print("\nOrders with Multiple Grand Total Values:")
print((order_total_check > 1).sum())

print("\nGrand Total Values in Sample Order:")
sample_order = df_cleaned["increment_id"].iloc[0]

print(
    df_cleaned[df_cleaned["increment_id"] == sample_order]
    [["increment_id", "item_id", "price", "qty_ordered", "grand_total"]]
)

# Count products in each order
products_per_order = df_cleaned.groupby("increment_id")["item_id"].count()

# Orders containing more than one product
multiple_product_orders = (products_per_order > 1).sum()

# Orders containing only one product
single_product_orders = (products_per_order == 1).sum()

print("\nSingle Product Orders:")
print(single_product_orders)

print("\nMultiple Product Orders:")
print(multiple_product_orders)

print("\nTotal Orders:")
print(len(products_per_order))
(products_per_order > 1).sum()
# Find an order containing multiple products
sample_order_id = products_per_order[products_per_order > 1].index[0]

# Display all products of that order
sample_order_data = df_cleaned[
    df_cleaned["increment_id"] == sample_order_id
]

print("\nSample Multiple Product Order:")
print(
    sample_order_data[
        ["increment_id", "item_id", "price", "qty_ordered", "grand_total"]
    ]
)
# Create order-level dataset
orders = df_cleaned.drop_duplicates(subset="increment_id")

print("\nOrder-Level Dataset Shape:")
print(orders.shape)

print("\nFirst 5 Orders:")
print(orders[["increment_id", "grand_total", "status"]].head())

# Total order value
total_order_value = orders["grand_total"].sum()

# Average order value
average_order_value = orders["grand_total"].mean()

print("\nTotal Order Value:")
print(round(total_order_value, 2))

print("\nAverage Order Value:")
print(round(average_order_value, 2))
# Order status analysis
order_status_counts = orders["status"].value_counts()

print("\nOrder Status Counts:")
print(order_status_counts)

print("\nUnique Order Statuses:")
print(orders["status"].unique())
# Order value according to status

status_order_value = orders.groupby("status")["grand_total"].agg(
    ["count", "sum", "mean"]
)

print("\nOrder Value by Status:")
print(status_order_value.round(2))
# BI Status Analysis

print("\nBI Status Counts:")
print(df_cleaned["BI Status"].value_counts())

print("\nUnique BI Status Values:")
print(df_cleaned["BI Status"].unique())
# Compare Order Status with BI Status

status_comparison = pd.crosstab(
    df_cleaned["status"],
    df_cleaned["BI Status"]
)

print("\nOrder Status vs BI Status:")
print(status_comparison)
# Date Range Analysis

df_cleaned["created_at"] = pd.to_datetime(
    df_cleaned["created_at"],
    errors="coerce"
)

print("\nDate Range:")
print("First Date:", df_cleaned["created_at"].min())
print("Last Date:", df_cleaned["created_at"].max())

print("\nOrders Per Year:")
print(orders.groupby("Year")["increment_id"].nunique())
# Monthly Order Analysis

monthly_orders = (
    orders.groupby(["Year", "Month"])["increment_id"]
    .nunique()
)

print("\nMonthly Orders:")
print(monthly_orders)


import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Convert Year and Month into proper dates
dates = pd.to_datetime({
    "year": monthly_orders.index.get_level_values(0),
    "month": monthly_orders.index.get_level_values(1),
    "day": 1
})

# Create a new Series with dates as index
monthly_orders_chart = pd.Series(
    monthly_orders.values,
    index=dates
)

# Monthly Orders Chart
plt.figure(figsize=(12, 5))


fig, ax = plt.subplots(figsize=(12, 5))

# Draw the chart
ax.plot(
    dates,
    monthly_orders.values,
    marker="o"
)

# Chart title and labels
ax.set_title("Monthly Orders Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Number of Orders")

# Show date labels after every 3 months
ax.xaxis.set_major_locator(
    mdates.MonthLocator(interval=3)
)

# Display month and year
ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

# Rotate labels for readability
fig.autofmt_xdate()

ax.grid(True)
plt.tight_layout()
plt.savefig("reports/monthly_orders_trend.png", dpi=300)
plt.show()


# Monthly Orders Bar Chart

plt.figure(figsize=(12, 5))

monthly_orders_chart.plot(
    kind="bar",
    title="Monthly Orders Comparison"
)

plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("reports/monthly_orders_bar_chart.png", dpi=300)
plt.show()

# November Category Analysis

november_data = df_cleaned[
    (df_cleaned["Month"] == 11) &
    (df_cleaned["Year"].isin([2016, 2017]))
]

category_orders = (
    november_data.groupby(["Year", "category_name_1"])["increment_id"]
    .nunique()
)

print("\nNovember Category Orders:")
print(category_orders)


# Grouped Bar Chart: November 2016 vs November 2017

category_comparison = (
    november_data.groupby(["category_name_1", "Year"])["increment_id"]
    .nunique()
    .unstack()
)

category_comparison = category_comparison.drop(index="\\N", errors="ignore")

category_comparison.plot(
    kind="bar",
    figsize=(14, 6),
    title="November Orders by Category: 2016 vs 2017"
)

plt.xlabel("Product Category")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45, ha="right")
plt.legend(["2016", "2017"], title="Year")
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("reports/november_category_comparison.png", dpi=300)
plt.show()


# Category-wise Sales Value Analysis

valid_data = df_cleaned[
    df_cleaned["category_name_1"].notna() &
    (df_cleaned["category_name_1"] != r"\N")
].copy()

# Calculate product row value
valid_data["item_value"] = (
    valid_data["price"] * valid_data["qty_ordered"]
)

# Group data by category
category_sales = (
    valid_data.groupby("category_name_1")
    .agg(
        total_quantity=("qty_ordered", "sum"),
        estimated_value=("item_value", "sum")
    )
    .sort_values("estimated_value", ascending=False)
)

print("\nCategory-wise Estimated Product Value:")
print(category_sales)


# Top 10 Categories by Estimated Product Value

top_10_categories = category_sales.head(10)

top_10_categories["estimated_value"].plot(
    kind="bar",
    figsize=(12, 5),
    title="Top 10 Categories by Estimated Product Value"
)

plt.xlabel("Product Category")
plt.ylabel("Estimated Product Value")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("reports/top_10_categories_value.png", dpi=300)
plt.show()

# Average Product Price by Category

category_avg_price = (
    valid_data.groupby("category_name_1")["price"]
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Product Price by Category:")
print(category_avg_price.head(10))

# Monthly Estimated Product Value

monthly_sales = (
    valid_data.groupby(["Year", "Month"])
    .apply(lambda x: (x["price"] * x["qty_ordered"]).sum())
)

print("\nMonthly Estimated Product Value:")
print(monthly_sales)

# Convert Year-Month index into proper dates

monthly_sales.index = pd.to_datetime([
    f"{int(year)}-{int(month):02d}-01"
    for year, month in monthly_sales.index
])

# Monthly Estimated Product Value - Line Chart

monthly_sales.plot(
    kind="line",
    figsize=(12, 5),
    marker="o",
    title="Monthly Estimated Product Value Trend"
)

plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda x, pos: f"{x / 1_000_000:.0f}M")
)

plt.xlabel("Year, Month")
plt.ylabel("Estimated Product Value")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/monthly_sales_trend.png", dpi=300)
plt.show()

# Payment Method Analysis

payment_analysis = (
    orders.groupby("payment_method")["increment_id"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nOrders by Payment Method:")
print(payment_analysis)

# Top 10 Payment Methods

payment_orders = (
    orders.groupby("payment_method")["increment_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

payment_orders.plot(
    kind="bar",
    figsize=(12, 5),
    title="Top 10 Payment Methods by Orders"
)

plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("reports/top_10_payment_methods.png", dpi=300)
plt.show()
# Payment Method Percentage Share

payment_method_orders = (
    orders.groupby("payment_method")["increment_id"]
    .nunique()
    .sort_values(ascending=False)
)

payment_percentage = (
    payment_method_orders / payment_method_orders.sum() * 100
).round(2)

print("\nPayment Method Percentage Share:")
print(payment_percentage)

# Payment Method Percentage Analysis

payment_percentage = (
    orders["payment_method"]
    .value_counts(normalize=True) * 100
)

print("\nPayment Method Percentage:")
print(payment_percentage.round(2))

# Order Status Distribution

status_counts = orders["status"].value_counts().head(10)

print("\nTop 10 Order Statuses:")
print(status_counts)

# Order Status Bar Chart

status_counts.plot(
    kind="bar",
    figsize=(10, 5),
    title="Order Status Distribution"
)

plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("reports/order_status_distribution.png", dpi=300)
plt.show()

# Order Completion Rate

total_orders = len(orders)

completed_orders = (
    orders["status"] == "complete"
).sum()

completion_rate = (
    completed_orders / total_orders
) * 100

print("\nTotal Orders:", total_orders)
print("Completed Orders:", completed_orders)
print("Order Completion Rate:", round(completion_rate, 2), "%")

# Top 10 Categories by Estimated Product Value

top_10_categories = category_sales.head(10)

top_10_categories["estimated_value"].plot(
    kind="bar",
    figsize=(12, 5),
    title="Top 10 Categories by Estimated Product Value"
)

plt.xlabel("Product Category")
plt.ylabel("Estimated Product Value")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y")
plt.tight_layout()

plt.savefig("reports/top_10_categories_value.png", dpi=300)
plt.show()