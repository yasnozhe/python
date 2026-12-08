import time
import dask.dataframe as dd
import numpy as np
import pandas as pd
n = 5_000_000
parquet_file = "big_5m.parquet"

df = pd.DataFrame({
    "group": np.random.choice(["G1", "G2", "G3", "G4"], size=n),
    "value": np.random.randn(n),
    "flag": np.random.randint(0, 2, size=n)
})
df.to_parquet(parquet_file, index=False)

ddf = dd.read_parquet(parquet_file).repartition(npartitions=16)

lazy_res = ddf[ddf["flag"] == 1].groupby("group")["value"].mean()

start = time.perf_counter()
pd_df = pd.read_parquet(parquet_file)
pd_res = pd_df[pd_df["flag"] == 1].groupby("group")["value"].mean()
t_pd = time.perf_counter() - start
start = time.perf_counter()
dask_res = lazy_res.compute()
t_dask = time.perf_counter() - start
print(f"Время pandas: {t_pd:.3f} с")
print(f"Время Dask:   {t_dask:.3f} с")
print("\nРезультат Dask:")
print(dask_res)