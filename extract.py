import pandas as pd

customers = pd.read_csv("Data/Customers.csv")
products = pd.read_csv("Data/Products.csv")
orders = pd.read_csv("Data/Orders.csv")
order_items = pd.read_csv("Data/Order_Items.csv")

print(customers.head())
print(products.head())
print(orders.head())
print(order_items.head())