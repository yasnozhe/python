import sqlite3
import time
import numpy as np

conn = sqlite3.connect("lab.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS orders_idx")
cur.execute("""
CREATE TABLE orders_idx (
    order_id INTEGER NOT NULL PRIMARY KEY,
    customer_code TEXT NOT NULL,
    amount REAL NOT NULL,
    status TEXT NOT NULL
)
""")
data = [
    (i, f"CUST_{i % 10000:05d}", float(i % 1000), "PAID" if i % 3 == 0 else "NEW")
    for i in range(1, 500_001)
]
cur.executemany("INSERT INTO orders_idx VALUES (?, ?, ?, ?)", data)
conn.commit()
t0 = time.perf_counter()
cur.execute("SELECT SUM(amount) FROM orders_idx WHERE customer_code = 'CUST_04242'")
res_no_idx = cur.fetchone()
t_no_idx = time.perf_counter() - t0
cur.execute("CREATE INDEX idx_orders_customer_code ON orders_idx (customer_code)")
conn.commit()
t0 = time.perf_counter()
cur.execute("SELECT SUM(amount) FROM orders_idx WHERE customer_code = 'CUST_04242'")
res_with_idx = cur.fetchone()
t_with_idx = time.perf_counter() - t0
print(f"SELECT без индекса: {t_no_idx * 1000:.3f} мс (результат: {res_no_idx[0]})")
print(f"SELECT с индексом:   {t_with_idx * 1000:.3f} мс (результат: {res_with_idx[0]})")

conn.close()