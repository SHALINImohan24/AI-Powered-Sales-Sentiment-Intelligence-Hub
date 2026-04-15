import sqlite3
import pandas as pd

# 1. Create a temporary SQL Database in your computer
conn = sqlite3.connect('olist_intelligence.db')

# 2. Load your CSVs into SQL Tables
pd.read_csv('data/olist_orders_dataset.csv').to_sql('orders', conn, if_exists='replace', index=False)
pd.read_csv('data/olist_order_items_dataset.csv').to_sql('items', conn, if_exists='replace', index=False)
pd.read_csv('data/olist_customers_dataset.csv').to_sql('customers', conn, if_exists='replace', index=False)

# 3. RUN A MASTER SQL QUERY 
# This shows you have "Intermediate SQL" skills (Joins + Aggregation)
query = """
SELECT 
    c.customer_state, 
    COUNT(o.order_id) as total_orders, 
    SUM(i.price) as total_revenue
FROM orders o
JOIN items i ON o.order_id = i.order_id
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_state
ORDER BY total_revenue DESC
LIMIT 5;
"""

sql_result = pd.read_sql_query(query, conn)
print("--- Top 5 States by Revenue (Calculated via SQL) ---")
print(sql_result)

conn.close()
