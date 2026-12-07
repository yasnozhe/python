import sqlite3
import time
import tracemalloc
import numpy as np
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///lab.db")
n_rows = 2_000_000
conn_raw = sqlite3.connect("lab.db")
cur = conn_raw.cursor()
cur.execute("DROP TABLE IF EXISTS events")
cur.execute("""
CREATE TABLE events (
    event_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    amount REAL
)
""")

event_ids = np.arange(1, n_rows + 1, dtype=np.int64)
user_ids = np.random.randint(1, 50_000, size=n_rows)
amounts = np.round(np.random.uniform(10.0, 500.0, size=n_rows), 2)
rows = list(zip(event_ids.tolist(), user_ids.tolist(), amounts.tolist()))
cur.executemany("INSERT INTO events (event_id, user_id, amount) VALUES (?, ?, ?)", rows)
conn_raw.commit()
conn_raw.close()

del event_ids, user_ids, amounts, rows
print("Таблица events (2 000 000 строк) создана.")
tracemalloc.start()
t0 = time.perf_counter()

df_full = pd.read_sql("SELECT amount FROM events", con=engine)
total_amount_full = df_full["amount"].sum()
count_full = len(df_full)

t_full = time.perf_counter() - t0
_, peak_full = tracemalloc.get_traced_memory()
tracemalloc.stop()
del df_full
tracemalloc.start()
t0 = time.perf_counter()
total_amount_chunks = 0.0
count_chunks = 0

for chunk in pd.read_sql("SELECT amount FROM events", con=engine, chunksize=100_000):
    total_amount_chunks += chunk["amount"].sum()
    count_chunks += len(chunk)
t_chunks = time.perf_counter() - t0
_, peak_chunks = tracemalloc.get_traced_memory()
tracemalloc.stop()
sql_agg = pd.read_sql(
    "SELECT COUNT(*) AS cnt, SUM(amount) AS total_amount FROM events",
    con=engine
)

print(f"Целиком:  сумма={total_amount_full:.2f}, строк={count_full}, время={t_full:.2f}с, пик памяти={peak_full/1024**2:.2f} МБ")
print(f"Чанками:  сумма={total_amount_chunks:.2f}, строк={count_chunks}, время={t_chunks:.2f}с, пик памяти={peak_chunks/1024**2:.2f} МБ")
print(f"SQL:      сумма={sql_agg['total_amount'].iloc[0]:.2f}, строк={sql_agg['cnt'].iloc[0]}")