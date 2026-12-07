import time
import tracemalloc
import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///lab.db")
big_df = pd.DataFrame({
    "id": range(1, 200_001),
    "name": [f"Employee_{i}" for i in range(1, 200_001)],
    "department": ["IT" if i % 4 == 0 else "Sales" for i in range(1, 200_001)],
    "salary": [50_000 + (i % 100) * 1_000 for i in range(1, 200_001)],
    "hire_date": ["2021-01-15"] * 200_000
})
big_df.to_sql("employees_bench", con=engine, if_exists="replace", index=False)

target_dept = "IT"
min_salary = 120_000
tracemalloc.start()
t0 = time.perf_counter()
df_all = pd.read_sql("SELECT * FROM employees_bench", con=engine)
df_filtered_pd = df_all[(df_all["department"] == target_dept) & (df_all["salary"] >= min_salary)]

t_pandas = time.perf_counter() - t0
_, peak_pandas = tracemalloc.get_traced_memory()
tracemalloc.stop()
tracemalloc.start()
t0 = time.perf_counter()

stmt = text("""
    SELECT *
    FROM employees_bench
    WHERE department = :dept AND salary >= :min_sal
""").bindparams(dept=target_dept, min_sal=min_salary)
with engine.connect() as conn:
    df_filtered_sql = pd.read_sql(stmt, con=conn)
t_sql = time.perf_counter() - t0
_, peak_sql = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"Строк найдено: {len(df_filtered_sql)}")
print(f"Pandas фильтрация: время = {t_pandas:.4f} с, пиковая память = {peak_pandas / 1024**2:.2f} МБ")
print(f"SQL фильтрация:    время = {t_sql:.4f} с, пиковая память = {peak_sql / 1024**2:.2f} МБ")