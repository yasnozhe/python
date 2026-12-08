import random
import string
import numpy as np
import pandas as pd

n = 200_000
letters = string.ascii_lowercase
categories = ["A", "B", "C", "D"]

descriptions = []
for _ in range(n):
    if random.random() < 0.15:
        descriptions.append(None)
    else:
        length = random.randint(20, 50)
        descriptions.append("".join(random.choices(letters, k=length)))
df = pd.DataFrame({
    "id": np.arange(1, n + 1),
    "category": np.random.choice(categories, size=n),
    "description": descriptions,
    "value": np.random.randn(n)
})

df.to_csv("lab_data.csv", index=False)

df_std = pd.read_csv("lab_data.csv")
df_arrow = pd.read_csv("lab_data.csv", dtype_backend="pyarrow")
mem_std = df_std.memory_usage(deep=True).sum() / 1024**2
mem_arrow = df_arrow.memory_usage(deep=True).sum() / 1024**2

print("Стандартный read_csv")
print(df_std.dtypes)
print(f"Память: {mem_std:.2f} МБ\n")

print("read_csv с dtype_backend='pyarrow'")
print(df_arrow.dtypes)
print(f"Память: {mem_arrow:.2f} МБ")