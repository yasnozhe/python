import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc

df_arrow = pd.read_csv("lab_data.csv", dtype_backend="pyarrow")

table = pa.Table.from_pandas(df_arrow)

print("Схема таблицы:")
print(table.schema)
print("Количество строк:", table.num_rows)

mask = pc.and_(
    pc.greater(table["value"], 0),
    pc.not_equal(table["category"], "D")
)
filtered_table = table.filter(mask)
print("Строк после фильтрации:", filtered_table.num_rows)

agg_table = filtered_table.group_by("category").aggregate([("value", "mean")])

res_df = agg_table.to_pandas(types_mapper=pd.ArrowDtype)
print("\nРезультат агрегации:")
print(res_df)

print("\nТипы результата:")
print(res_df.dtypes)
print("Все колонки имеют ArrowDtype:", all(isinstance(dt, pd.ArrowDtype) for dt in res_df.dtypes))