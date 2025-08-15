
# TASK 7 — Basic Sales Summary from SQLite using Python

This repository contains a tiny SQLite database and a Python script that:
- Connects to `sales_data.db`
- Runs a simple SQL `GROUP BY` query to compute total quantities and revenue per product
- Prints the results
- Plots a basic bar chart of revenue by product (`sales_chart.png`)

## Files
- `sales_data.db` — SQLite database with a single table `sales`
- `task7_sales_summary.py` — Python script to run the summary and generate the chart
- `output.txt` — Sample console output captured when the script was run
- `sales_chart.png` — Bar chart image produced by the script
- `requirements.txt` — Python package requirements
- `LICENSE` — MIT license

## How to Run
```bash
# 1) (Optional) Create and activate a virtual environment
# python -m venv .venv
# .venv\Scripts\activate  (Windows)
# source .venv/bin/activate (macOS/Linux)

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the script
python task7_sales_summary.py
```

The script reads from `sales_data.db` in the same folder, prints a summary, and saves a chart as `sales_chart.png`.

## SQL Used
```sql
SELECT product, SUM(quantity) AS total_qty, ROUND(SUM(quantity * price), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
```

## Interview Questions (Quick Answers)
- **How did you connect Python to a database?** Using `sqlite3.connect("sales_data.db")` and then running SQL with pandas `read_sql_query`.
- **What SQL query did you run?** A `SELECT` with `SUM()` aggregations and `GROUP BY product` to compute totals and revenue.
- **What does `GROUP BY` do?** It groups rows by a column (here `product`) so aggregate functions like `SUM()` apply per group.
- **How did you calculate revenue?** `SUM(quantity * price)` directly in SQL.
- **How did you visualize the result?** A basic matplotlib bar chart of `revenue` vs `product` saved as `sales_chart.png`.
- **What does pandas do in your code?** It executes SQL and returns a DataFrame for easy printing and plotting.
- **What’s the benefit of using SQL inside Python?** You get the power of SQL for summarization with Python’s ecosystem for analysis and visualization in one place.
- **Could you run the same SQL query directly in DB Browser for SQLite?** Yes—open `sales_data.db`, paste the SQL, and run it in the Execute SQL tab.

## GitHub Submission Tips
1. Create a **new** GitHub repository (e.g., `task7-sqlite-sales-summary`).
2. Add these files to the repo and commit.
3. Push to GitHub and include the repo link in your submission form.
4. Include a short demo screenshot of the chart if you like (use `sales_chart.png`).

---

**Author:** Your Name  
**Date:** 2025-08-15
