import pandas as pd

# Load datasets

customers = pd.read_csv("Data/Customers.csv")
products = pd.read_csv("Data/Products.csv")
orders = pd.read_csv("Data/Orders.csv")
order_items = pd.read_csv("Data/Order_Items.csv")

print("Datasets Loaded Successfully")

# ---------------------------------------------------
# Merge Orders with Customers
# ---------------------------------------------------

merged_df = pd.merge(
    orders,
    customers,
    on="Customer_ID",
    how="left"
)

# ---------------------------------------------------
# Merge with Order Items
# ---------------------------------------------------

merged_df = pd.merge(
    merged_df,
    order_items,
    on="Order_ID",
    how="left"
)

# ---------------------------------------------------
# Merge with Products
# ---------------------------------------------------

merged_df = pd.merge(
    merged_df,
    products,
    on="Product_ID",
    how="left"
)

# ---------------------------------------------------
# Create Revenue Column
# ---------------------------------------------------

merged_df["Revenue"] = (
    merged_df["Quantity"] *
    merged_df["Price"]
)

# ---------------------------------------------------
# Reorder Columns
# ---------------------------------------------------

merged_df = merged_df[
    [
        "Order_ID",
        "Order_Date",
        "Customer_ID",
        "Customer_Name",
        "City",
        "State",
        "Product_ID",
        "Product_Name",
        "Category",
        "Price",
        "Quantity",
        "Revenue"
    ]
]

# ---------------------------------------------------
# Save Output
# ---------------------------------------------------

merged_df.to_csv(
    "Output/Transformed_Ecommerce.csv",
    index=False
)

print("\nTransformation Completed Successfully")
print("File Saved: Output/Transformed_Ecommerce.csv")

print("\nDataset Shape:")
print(merged_df.shape)

print("\nFirst 5 Rows:")
print(merged_df.head())