import pandas as pd

# Load datasets
customers = pd.read_csv("Data/Customers.csv")
products = pd.read_csv("Data/Products.csv")
orders = pd.read_csv("Data/Orders.csv")
order_items = pd.read_csv("Data/Order_Items.csv")

print("=" * 50)
print("DATA VALIDATION REPORT")
print("=" * 50)

# -------------------------
# Missing Values
# -------------------------

print("\n1. Missing Values")

print("\nCustomers")
print(customers.isnull().sum())

print("\nProducts")
print(products.isnull().sum())

print("\nOrders")
print(orders.isnull().sum())

print("\nOrder Items")
print(order_items.isnull().sum())

# -------------------------
# Duplicate IDs
# -------------------------

print("\n2. Duplicate IDs")

print("Duplicate Customer_ID:",
      customers["Customer_ID"].duplicated().sum())

print("Duplicate Product_ID:",
      products["Product_ID"].duplicated().sum())

print("Duplicate Order_ID:",
      orders["Order_ID"].duplicated().sum())

print("Duplicate Order_Item_ID:",
      order_items["Order_Item_ID"].duplicated().sum())

# -------------------------
# Invalid Prices
# -------------------------

print("\n3. Invalid Prices")

invalid_price = products[products["Price"] <= 0]

print("Invalid Product Prices:",
      len(invalid_price))

# -------------------------
# Invalid Quantities
# -------------------------

print("\n4. Invalid Quantities")

invalid_qty = order_items[order_items["Quantity"] <= 0]

print("Invalid Quantities:",
      len(invalid_qty))

# -------------------------
# Referential Integrity
# -------------------------

print("\n5. Referential Integrity Checks")

invalid_customers = orders[
    ~orders["Customer_ID"].isin(customers["Customer_ID"])
]

print("Orders with Invalid Customer_ID:",
      len(invalid_customers))

invalid_orders = order_items[
    ~order_items["Order_ID"].isin(orders["Order_ID"])
]

print("Order_Items with Invalid Order_ID:",
      len(invalid_orders))

invalid_products = order_items[
    ~order_items["Product_ID"].isin(products["Product_ID"])
]

print("Order_Items with Invalid Product_ID:",
      len(invalid_products))

print("\nValidation Completed Successfully")