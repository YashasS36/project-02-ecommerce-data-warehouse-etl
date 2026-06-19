# 🛒 E-Commerce Data Warehouse & ETL Pipeline using **Python, PostgreSQL, SQL, and Power BI**.

## 📌 Project Overview

**Project 02 of my Data Engineering Portfolio Roadmap**

This project focuses on designing and developing an **end-to-end E-Commerce Data Warehouse solution** using **Python, PostgreSQL, SQL, and Power BI**.

The objective of this project is to transform raw e-commerce transactional data into a structured, analytics-ready data warehouse by implementing a complete **ETL (Extract, Transform, Load) pipeline**.

The project follows real-world Data Engineering practices by performing data extraction, data validation, data transformation, dimensional modeling, database loading, and analytical querying.

The final solution includes a **Star Schema Data Warehouse** consisting of Fact and Dimension tables designed for efficient business analysis and reporting.


# 🎯 Business Objective

E-commerce platforms generate large amounts of data from customers, products, orders, and transactions. Raw operational data is often inconsistent and difficult to analyze directly.

This project addresses these challenges by:

- Building an automated ETL pipeline
- Performing data quality validation
- Cleaning and transforming raw datasets
- Designing a scalable Data Warehouse architecture
- Creating Fact and Dimension tables
- Loading data into PostgreSQL
- Performing business analysis using SQL
- Preparing datasets for Power BI reporting

# 🏗️ Project Architecture

Raw E-Commerce CSV Data
(Customers, Products, Orders, Order Items)

              |
              ▼

        Extract Layer
       Python + Pandas

              |
              ▼

     Data Validation Layer
   Data Quality Checks

              |
              ▼

   Transformation Layer
 Data Cleaning + Business Logic

              |
              ▼

      Data Warehouse
       Star Schema

       ┌─────────────────┐
       │                 │
       ▼                 ▼

Dimension Tables      Fact Table

Dim_Customers         Fact_Sales
Dim_Products
Dim_Date

              |
              ▼

      PostgreSQL Database

              |
              ▼

   SQL Analytics + Power BI Dashboard

# 🛠️ Technology Stack

| Technology   | Purpose |
|--------------|---------|
| Python       | ETL Pipeline Development |
| Pandas       | Data Cleaning and Transformation |
| PostgreSQL   | Data Warehouse Database |
| SQL          | Analytics Queries and Data Analysis |
| Power BI     | Interactive Dashboard Development |
| Git & GitHub | Version Control and Documentation |

# 📂 Dataset Description

The project uses four raw e-commerce datasets:

## Customers.csv

Contains customer information:

- Customer_ID
- Customer_Name
- Email
- Location

## Products.csv

Contains product details:

- Product_ID
- Product_Name
- Category
- Price

## Orders.csv

Contains order transaction details:

- Order_ID
- Customer_ID
- Order_Date

## Order_Items.csv

Contains product-level transaction details:

- Order_ID
- Product_ID
- Quantity

# 🔄 ETL Pipeline Workflow

## 1. Extract Phase

**Script: extract.py**

The extraction process:

- Reads raw CSV files
- Loads datasets using Pandas
- Converts raw files into structured DataFrames
- Prepares data for further processing

Input datasets:

- Customers.csv
- Products.csv
- Orders.csv
- Order_Items.csv

## 2. Validation Phase

**Script: validate.py**

Performed data quality checks:

- Missing value detection
- Duplicate record checking
- Data type validation
- Invalid price validation
- Invalid quantity validation
- Primary key validation

Purpose:

To ensure clean, accurate, and reliable data before transformation and loading.

## 3. Transformation Phase

**Script: transform.py**

Transformation activities:

- Merged order and product datasets
- Cleaned and standardized columns
- Applied business transformation rules
- Generated calculated business metrics

Business Calculation:

Revenue = Quantity × Price

Output:

Transformed_Ecommerce.csv

## 4. Data Warehouse Modeling

**Script: fact_table.py**

A Star Schema Data Warehouse model was created.

## Dimension Tables

### Dim_Customers

Stores customer-related information:

- Customer_ID
- Customer_Name
- Email
- Location


### Dim_Products

Stores product-related information:

- Product_ID
- Product_Name
- Category
- Price


### Dim_Date

Stores time-related information:

- Date_ID
- Order_Date
- Year
- Month
- Day


## Fact Table

### Fact_Sales

Stores transactional business metrics:

- Order_ID
- Customer_ID
- Product_ID
- Date_ID
- Quantity
- Price
- Revenue

# 📁 Project Structure

```
project-02-ecommerce-data-warehouse-etl/

│
├── Data/
│   ├── Customers.csv
│   ├── Products.csv
│   ├── Orders.csv
│   └── Order_Items.csv
│
├── Scripts/
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   ├── fact_table.py
│   └── load.py
│
├── Output/
│   ├── Transformed_Ecommerce.csv
│   ├── Dim_Customers.csv
│   ├── Dim_Products.csv
│   ├── Dim_Date.csv
│   └── Fact_Sales.csv
│
├── SQL/
│   ├── create_tables.sql
│   ├── load_data.sql
│   └── analytics_queries.sql
│
├── PowerBI/
   └── Ecommerce_Analytics_Dashboard.pbix



# 🗄️ PostgreSQL Data Warehouse

The transformed datasets are loaded into PostgreSQL to create an analytical data warehouse.

SQL implementation includes:

## create_tables.sql

Responsibilities:

- Creates database tables
- Defines primary keys
- Defines foreign key relationships
- Establishes Fact and Dimension table structure


## load_data.sql

Responsibilities:

- Loads transformed CSV files into PostgreSQL tables
- Populates Dimension and Fact tables


## analytics_queries.sql

Includes business analysis queries such as:

- Total Revenue Analysis
- Total Orders Analysis
- Customer Purchase Analysis
- Product Performance Analysis
- Category-wise Sales Analysis
- Monthly Revenue Trends
- Top Selling Products


# 📊 Power BI Dashboard

The PostgreSQL Data Warehouse is designed to connect with Power BI for business intelligence reporting.

Dashboard insights include:

## KPI Metrics

- Total Revenue
- Total Orders
- Total Customers
- Average Order Value


## Visualizations

- Monthly Revenue Trend
- Category-wise Sales Analysis
- Product Performance
- Customer Insights
- Revenue Distribution

# 🚀 How to Run the Project

## Step 1: Clone Repository

```
git clone <repository-url>
```

## Step 2: Install Dependencies

```
pip install -r requirements.txt
```

## Step 3: Execute ETL Pipeline

Run scripts in the following order:

```
python Scripts/extract.py

python Scripts/validate.py

python Scripts/transform.py

python Scripts/fact_table.py

python Scripts/load.py
```

## Step 4: Load Data into PostgreSQL

Execute SQL scripts:

create_tables.sql

load_data.sql

analytics_queries.sql

# 🎓 Skills Demonstrated

This project demonstrates practical Data Engineering skills:

- ETL Pipeline Development
- Python Data Processing
- Data Cleaning and Validation
- SQL Development
- PostgreSQL Database Management
- Data Warehouse Architecture
- Star Schema Data Modeling
- Fact and Dimension Tables
- Data Pipeline Development
- Business Analytics
- Power BI Reporting


# 🔮 Future Enhancements

Future improvements planned:

- Automate ETL workflows using Apache Airflow
- Deploy pipelines using Azure Data Factory
- Store data in Azure Data Lake
- Implement incremental data loading
- Build cloud-based Data Warehouse solutions
- Develop advanced Power BI dashboards


# 👨‍💻 Author

**Yashas S**

Aspiring Data Engineer

Skills:

Python | SQL | PostgreSQL | Power BI | ETL | Data Warehousing | Cloud Data Engineering


⭐ This project is part of my Data Engineering Portfolio Roadmap, focused on building real-world end-to-end data engineering solutions.

