import time
import dask.dataframe as dd
import numpy as np
import pandas as pd
import pyarrow as pa

n = 2_000_000
file_path = "pipeline_arrow.parquet"

base_df = pd.DataFrame({
    "region": pd.Series(
        np.random.choice(["North", "South", "West", "East"], size=n),
        dtype=pd.ArrowDtype(pa.string())
    ),
    "segment": pd.Series(
        np.random.choice(["Retail", "B2B", "Online"], size=n),
        dtype=pd.ArrowDtype(pa.string())
    ),
    "amount": pd.Series(
        np.random.uniform(5.0, 1000.0, size=n),
        dtype="float64[pyarrow]"
    )
})
base_df.to_parquet(file_path, index=False)
del base_df

start = time.perf_counter()
df_np = pd.read_parquet(file_path)
res_np = (
    df_np[df_np["amount"] > 200]
    .groupby(["region", "segment"])["amount"]
    .agg(["count", "sum", "mean"])
)
t_np = time.perf_counter() - start

start = time.perf_counter()
df_ar = pd.read_parquet(file_path, dtype_backend="pyarrow")
res_ar = (
    df_ar[df_ar["amount"] > 200]
    .groupby(["region", "segment"])["amount"]
    .agg(["count", "sum", "mean"])
)
t_ar = time.perf_counter() - start

start = time.perf_counter()
ddf = dd.read_parquet(file_path, dtype_backend="pyarrow")
res_dask = (
    ddf[ddf["amount"] > 200]
    .groupby(["region", "segment"])["amount"]
    .agg(["count", "sum", "mean"])
    .compute()
)
t_dask = time.perf_counter() - start
print(f"Классический pandas: {t_np:.3f} с")
print(f"pandas + Arrow:      {t_ar:.3f} с")
print(f"Dask + Arrow:        {t_dask:.3f} с")
print("\nИтоговая таблица (Dask + Arrow):")
print(res_dask.head(10))