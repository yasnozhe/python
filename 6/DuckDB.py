import time
import numpy as np
import pandas as pd
import duckdb
from sqlalchemy import create_engine

n = 200_000
df_parquet = pd.DataFrame({
    "id": np.arange(1, n + 1),
    "dept": np.where(np.arange(n) % 3 == 0, "Engineering", np.where(np.arange(n) % 3 == 1, "Sales", "HR")),
    "salary": np.random.randint(60_000, 220_000, size=n)
})
parquet_path = "employees_200k.parquet"
df_parquet.to_parquet(parquet_path, index=False)

con_duck = duckdb.connect()
t0 = time.perf_counter()
df_duck_result = con_duck.execute(f"""
    SELECT
        dept,
        COUNT(*) AS emp_count,
        AVG(salary) AS avg_salary,
        MAX(salary) AS max_salary
    FROM read_parquet('{parquet_path}')
    GROUP BY dept
    ORDER BY avg_salary DESC
""").df()
t_duck = time.perf_counter() - t0
engine = create_engine("sqlite:///lab.db")
df_parquet.to_sql("emp_200k_sq", con=engine, if_exists="replace", index=False, chunksize=5000)
t0 = time.perf_counter()
df_sq_raw = pd.read_sql("SELECT dept, salary FROM emp_200k_sq", con=engine)
df_sq_result = (
    df_sq_raw.groupby("dept", as_index=False)
    .agg(emp_count=("salary", "count"), avg_salary=("salary", "mean"), max_salary=("salary", "max"))
    .sort_values("avg_salary", ascending=False)
)
t_sq_chain = time.perf_counter() - t0

print("Результат DuckDB:")
print(df_duck_result)
print(f"\nВремя DuckDB (прямо по Parquet -> DataFrame): {t_duck:.4f} с")
print(f"Время цепочки SQLite -> pandas -> groupby:      {t_sq_chain:.4f} с") 
con_duck.close()