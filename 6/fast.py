import sqlite3
import time
import numpy as np
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///lab.db")
n = 200_000
df_200k = pd.DataFrame({
    "id": np.arange(1, n + 1),
    "category": np.where(np.arange(n) % 2 == 0, "A", "B"),
    "value": np.random.randn(n)
})

t0 = time.perf_counter()
df_200k.to_sql("fast_default", con=engine, if_exists="replace", index=False)
t_default = time.perf_counter() - t0

t0 = time.perf_counter()
df_200k.to_sql("fast_multi", con=engine, if_exists="replace", index=False, method="multi", chunksize=300)
t_multi = time.perf_counter() - t0

conn_sq = sqlite3.connect("lab.db")
cur = conn_sq.cursor()
cur.execute("DROP TABLE IF EXISTS fast_executemany")
cur.execute("CREATE TABLE fast_executemany (id INTEGER, category TEXT, value REAL)")

rows = list(df_200k.itertuples(index=False, name=None))
t0 = time.perf_counter()
cur.executemany("INSERT INTO fast_executemany (id, category, value) VALUES (?, ?, ?)", rows)
conn_sq.commit()
t_exec = time.perf_counter() - t0
conn_sq.close()

print(f"По умолчанию: {t_default:.3f} с")
print(f"method='multi': {t_multi:.3f} с")
print(f"executemany:    {t_exec:.3f} с")

t0 = time.perf_counter()
df_200k.to_sql("fast_mode_test", con=engine, if_exists="replace", index=False, chunksize=5000)
t_replace = time.perf_counter() - t0
t0 = time.perf_counter()
df_200k.to_sql("fast_mode_test", con=engine, if_exists="append", index=False, chunksize=5000)
t_append = time.perf_counter() - t0

print(f"if_exists='replace': {t_replace:.3f} с")
print(f"if_exists='append':  {t_append:.3f} с")