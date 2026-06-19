CREATE TABLE Dim_Customers (
    Customer_ID INT PRIMARY KEY,
    Customer_Name VARCHAR(100),
    City VARCHAR(50),
    State VARCHAR(50)
);

CREATE TABLE Dim_Products (
    Product_ID INT PRIMARY KEY,
    Product_Name VARCHAR(100),
    Category VARCHAR(50),
    Price DECIMAL(10,2)
);

CREATE TABLE Dim_Date (
    Order_Date DATE PRIMARY KEY,
    Year INT,
    Month INT,
    Day INT,
    Quarter INT
);

CREATE TABLE Fact_Sales (
    Order_ID INT PRIMARY KEY,
    Order_Date DATE,
    Customer_ID INT,
    Product_ID INT,
    Quantity INT,
    Revenue DECIMAL(10,2),

    FOREIGN KEY (Customer_ID)
        REFERENCES Dim_Customers(Customer_ID),

    FOREIGN KEY (Product_ID)
        REFERENCES Dim_Products(Product_ID),

    FOREIGN KEY (Order_Date)
        REFERENCES Dim_Date(Order_Date)
);