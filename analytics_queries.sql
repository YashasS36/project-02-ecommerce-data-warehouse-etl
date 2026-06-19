-- ============================================
-- E-Commerce Data Warehouse Analytics Queries
-- ============================================

-- 1. Total Revenue
SELECT
    SUM(Revenue) AS Total_Revenue
FROM Fact_Sales;

-- 2. Total Orders
SELECT
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM Fact_Sales;

-- 3. Average Order Value
SELECT
    ROUND(SUM(Revenue) / COUNT(DISTINCT Order_ID), 2) AS Average_Order_Value
FROM Fact_Sales;

-- 4. Total Quantity Sold
SELECT
    SUM(Quantity) AS Total_Quantity_Sold
FROM Fact_Sales;

-- 5. Revenue by Product
SELECT
    p.Product_Name,
    SUM(f.Revenue) AS Total_Revenue
FROM Fact_Sales f
JOIN Dim_Products p
    ON f.Product_ID = p.Product_ID
GROUP BY p.Product_Name
ORDER BY Total_Revenue DESC;

-- 6. Top 5 Best-Selling Products
SELECT
    p.Product_Name,
    SUM(f.Quantity) AS Units_Sold
FROM Fact_Sales f
JOIN Dim_Products p
    ON f.Product_ID = p.Product_ID
GROUP BY p.Product_Name
ORDER BY Units_Sold DESC
LIMIT 5;

-- 7. Revenue by Category
SELECT
    p.Category,
    SUM(f.Revenue) AS Total_Revenue
FROM Fact_Sales f
JOIN Dim_Products p
    ON f.Product_ID = p.Product_ID
GROUP BY p.Category
ORDER BY Total_Revenue DESC;

-- 8. Customer Spending Analysis
SELECT
    c.Customer_Name,
    SUM(f.Revenue) AS Total_Spent
FROM Fact_Sales f
JOIN Dim_Customers c
    ON f.Customer_Key = c.Customer_ID
GROUP BY c.Customer_Name
ORDER BY Total_Spent DESC;

-- 9. Top 5 Customers
SELECT
    c.Customer_Name,
    SUM(f.Revenue) AS Total_Spent
FROM Fact_Sales f
JOIN Dim_Customers c
    ON f.Customer_ID = c.Customer_ID
GROUP BY c.Customer_Name
ORDER BY Total_Spent DESC
LIMIT 5;

-- 10. Monthly Revenue Trend
SELECT
    d.Year,
    d.Month,
    SUM(f.Revenue) AS Monthly_Revenue
FROM Fact_Sales f
JOIN Dim_Date d
    ON f.Order_Date = d.Order_Date
GROUP BY d.Year, d.Month
ORDER BY d.Year, d.Month;

-- 11. Orders by Month
SELECT
    d.Month,
    COUNT(DISTINCT f.Order_ID) AS Orders_Count
FROM Fact_Sales f
JOIN Dim_Date d
    ON f.Order_Date = d.Order_Date
GROUP BY d.Month
ORDER BY d.Month;

-- 12. Revenue by Customer City
SELECT
    c.City,
    SUM(f.Revenue) AS Total_Revenue
FROM Fact_Sales f
JOIN Dim_Customers c
    ON f.Customer_ID = c.Customer_ID
GROUP BY c.City
ORDER BY Total_Revenue DESC;

-- 13. Product Performance Analysis
SELECT
    p.Product_Name,
    SUM(f.Quantity) AS Quantity_Sold,
    SUM(f.Revenue) AS Revenue
FROM Fact_Sales f
JOIN Dim_Products p
    ON f.Product_ID = p.Product_ID
GROUP BY p.Product_Name
ORDER BY Revenue DESC;

-- 14. Customer Lifetime Value
SELECT
    c.Customer_Name,
    COUNT(DISTINCT f.Order_ID) AS Orders_Count,
    SUM(f.Revenue) AS Lifetime_Value
FROM Fact_Sales f
JOIN Dim_Customers c
    ON f.Customer_ID = c.Customer_ID
GROUP BY c.Customer_Name
ORDER BY Lifetime_Value DESC;

-- 15. Data Quality Checks
SELECT COUNT(*) AS Fact_Rows
FROM Fact_Sales;

SELECT COUNT(*) AS Customer_Rows
FROM Dim_Customers;

SELECT COUNT(*) AS Product_Rows
FROM Dim_Products;

SELECT COUNT(*) AS Date_Rows
FROM Dim_Date;