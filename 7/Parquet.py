import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.dataset as ds
import pyarrow.parquet as pq
n = 300_000

dates = pd.to_datetime(
    np.random.choice(pd.date_range("2023-01-01", "2024-12-31"), size=n)
)
df = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "region": np.random.choice(["North", "South", "West", "East"], size=n),
    "order_date": dates,
    "amount": np.random.uniform(10.0, 2000.0, size=n),
    "customer": [f"cust_{i}" for i in np.random.randint(1, 50_000, size=n)]
})

df["year"] = df["order_date"].dt.year

out_dir = "sales_parquet"
table = pa.Table.from_pandas(df, preserve_index=False)
pq.write_to_dataset(table, root_path=out_dir, partition_cols=["region", "year"])

df_pq = pd.read_parquet(
    out_dir,
    filters=[("region", "==", "North"), ("amount", ">", 500)]
)

dataset = ds.dataset(out_dir, partitioning="hive")
fragments_all = list(dataset.get_fragments())

region_filter = ds.field("region") == "North"
full_filter = (ds.field("region") == "North") & (ds.field("amount") > 500)
fragments_filtered = list(dataset.get_fragments(filter=region_filter))

print(f"Фрагментов всего: {len(fragments_all)}, после фильтра по region: {len(fragments_filtered)}")
filtered_tbl = dataset.to_table(filter=full_filter)
df_ds = filtered_tbl.to_pandas(types_mapper=pd.ArrowDtype)

print(f"Строк через read_parquet: {len(df_pq)}")
print(f"Строк через Arrow Dataset: {len(df_ds)}")
print("Совпадает ли количество строк:", len(df_pq) == len(df_ds))