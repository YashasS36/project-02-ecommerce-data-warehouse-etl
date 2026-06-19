import pandas as pd

# Load transformed dataset

df = pd.read_csv("Output/Transformed_Ecommerce.csv")

# --------------------------------------
# Create Customer Dimension
# --------------------------------------

dim_customers = df[
    [
        "Customer_ID",
        "Customer_Name",
        "City",
        "State"
    ]
].drop_duplicates()

# --------------------------------------
# Create Product Dimension
# --------------------------------------

dim_products = df[
    [
        "Product_ID",
        "Product_Name",
        "Category",
        "Price"
    ]
].drop_duplicates()

# --------------------------------------
# Create Date Dimension
# --------------------------------------

dim_date = df[
    ["Order_Date"]
].drop_duplicates()

dim_date["Order_Date"] = pd.to_datetime(
    dim_date["Order_Date"]
)

dim_date["Year"] = dim_date["Order_Date"].dt.year
dim_date["Month"] = dim_date["Order_Date"].dt.month
dim_date["Day"] = dim_date["Order_Date"].dt.day
dim_date["Quarter"] = dim_date["Order_Date"].dt.quarter

# --------------------------------------
# Create Fact Table
# --------------------------------------

fact_sales = df[
    [
        "Order_ID",
        "Order_Date",
        "Customer_ID",
        "Product_ID",
        "Quantity",
        "Revenue"
    ]
]

# --------------------------------------
# Save Dimension Tables
# --------------------------------------

dim_customers.to_csv(
    "Output/Dim_Customers.csv",
    index=False
)

dim_products.to_csv(
    "Output/Dim_Products.csv",
    index=False
)

dim_date.to_csv(
    "Output/Dim_Date.csv",
    index=False
)

# --------------------------------------
# Save Fact Table
# --------------------------------------

fact_sales.to_csv(
    "Output/Fact_Sales.csv",
    index=False
)

print("Star Schema Created Successfully")

print("\nCustomer Dimension Shape:")
print(dim_customers.shape)

print("\nProduct Dimension Shape:")
print(dim_products.shape)

print("\nDate Dimension Shape:")
print(dim_date.shape)

print("\nFact Table Shape:")
print(fact_sales.shape)