import time
import numpy as np
import pandas as pd

n = 1_000_000
df = pd.DataFrame({
    "city": np.random.choice(["Moscow", "Berlin", "Paris", "Rome", "Madrid"], size=n),
    "product": np.random.choice(["Phone", "Laptop", "Tablet", "Watch"], size=n),
    "status": np.random.choice(["new", "paid", "shipped", "done"], size=n),
})

mem_numpy = df.memory_usage(deep=True).sum() / 1024**2
print(f"Память (NumPy object): {mem_numpy:.2f} МБ")

df_arrow = df.convert_dtypes(dtype_backend="pyarrow")
mem_arrow = df_arrow.memory_usage(deep=True).sum() / 1024**2
print(f"Память (PyArrow):      {mem_arrow:.2f} МБ")

t0 = time.perf_counter()
res_numpy = df.groupby(["city", "product"]).size()
t_numpy = time.perf_counter() - t0
t0 = time.perf_counter()
res_arrow = df_arrow.groupby(["city", "product"]).size()
t_arrow = time.perf_counter() - t0
print(f"Время groupby (NumPy): {t_numpy:.4f} с")
print(f"Время groupby (Arrow): {t_arrow:.4f} с")