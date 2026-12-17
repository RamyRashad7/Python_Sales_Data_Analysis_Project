# Sales Data Analysis using Python

## Project Overview

A beginner-friendly data analysis portfolio project using Python and
Pandas to clean sales data, calculate business KPIs, compare product,
category, customer, and regional performance, and create a sales
analysis dashboard.

## Tools & Technologies

-   Python 3.9+
-   Pandas
-   Matplotlib

## Key Features

-   Load sales data from a CSV file
-   Remove duplicate records and handle missing or invalid values
-   Convert order dates and create a monthly analysis field
-   Analyze sales and profit by month, product, region, and category
-   Identify the top-performing products and customers
-   Generate a dashboard to visualize sales performance
-   Export cleaned data and analysis summaries

## Key Business KPIs

-   **Total Sales:** Sum of sales revenue.
-   **Total Profit:** Sum of profit.
-   **Average Order Value:** Average sales amount per unique order.
-   **Profit Margin:** Total profit as a percentage of total sales.
-   **Unique Orders:** Number of distinct orders.

## How to Run the Project

1.  Make sure Python 3.9 or later is installed.

2.  Install the required libraries:

    ``` bash
    pip install -r requirements.txt
    ```

3.  Place `main.py` and `sales_data.csv` in the same folder.

4.  Run the script:

    ``` bash
    python main.py
    ```

5.  Review the generated output files in the project folder.

## Generated Outputs

-   `cleaned_sales_data.csv` --- cleaned dataset.
-   `sales_by_month.csv` --- sales and profit grouped by month.
-   `sales_by_product.csv` --- sales and profit grouped by product.
-   `sales_analysis_dashboard.png` --- dashboard containing sales
    visualizations.
-   `analysis_summary.txt` --- summary of the main analysis results.

## Dataset Note

The project expects a file named `sales_data.csv` in the same folder as
`main.py`. If the dataset is synthetic and created for demonstration or
portfolio practice, mention that here. Do not describe it as synthetic
unless that is accurate.

## Project Structure

``` text
Sales-Data-Analysis/
├── main.py
├── sales_data.csv
├── README.md
└── requirements.txt
```
