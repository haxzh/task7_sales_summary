# task7_sales_summary.py
# Tiny script that connects to SQLite, runs a GROUP BY query, prints results, and saves a bar chart.
# Requirements: Python 3.x with sqlite3 (built-in), pandas, matplotlib

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Connect to the local SQLite database file
    conn = sqlite3.connect("sales_data.db")
    
    # Basic SQL query with GROUP BY
    query = """
    SELECT 
        product, 
        SUM(quantity) AS total_qty, 
        ROUND(SUM(quantity * price), 2) AS revenue
    FROM sales
    GROUP BY product
    ORDER BY revenue DESC;
    """
    
    df = pd.read_sql_query(query, conn)
    
    # Print results
    print("=== Basic Sales Summary (by Product) ===")
    print(df.to_string(index=False))
    
    # Optional: quick overall checks
    overall = pd.read_sql_query("SELECT COUNT(*) AS rows, ROUND(SUM(quantity*price),2) AS total_revenue FROM sales;", conn)
    print("\n=== Overall ===")
    print(overall.to_string(index=False))
    
    # Simple bar chart (no custom colors/styles)
    plt.figure()
    plt.bar(df["product"], df["revenue"])
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("sales_chart.png")
    plt.close()
    
    conn.close()

if __name__ == "__main__":
    main()
