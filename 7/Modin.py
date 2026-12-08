import time
import numpy as np
import pandas as pd
import modin.pandas as mpd

n = 2_000_000
data = {
    "dept": np.random.choice(["IT", "HR", "Sales", "Ops"], size=n),
    "salary": np.random.randint(40_000, 200_000, size=n),
    "bonus": np.random.uniform(0.0, 1.0, size=n)
}

df_pd = pd.DataFrame(data)
start = time.perf_counter()
res_pd = df_pd[df_pd["salary"] > 100_000].groupby("dept")["bonus"].mean()
t_pd = time.perf_counter() - start
df_mpd = mpd.DataFrame(data)
start = time.perf_counter()
res_mpd = df_mpd[df_mpd["salary"] > 100_000].groupby("dept")["bonus"].mean()
t_mpd = time.perf_counter() - start
print(f"pandas: {t_pd:.3f} с | Modin: {t_mpd:.3f} с")

df_pd.to_parquet("modin_data.parquet", index=False)
df_from_disk = mpd.read_parquet("modin_data.parquet")
summary_disk = df_from_disk.groupby("dept")["salary"].agg(["count", "mean"])
print("\nАгрегация из файла через Modin:")
print(summary_disk)