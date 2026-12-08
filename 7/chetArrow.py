import pandas as pd
import pyarrow as pa

table = pa.table({
    "id": pa.array([1, 2, 3], type=pa.int64()),
    "name": pa.array(["Alice", "Bob", "Eve"], type=pa.string()),
    "created_at": pa.array(
        pd.to_datetime(["2025-01-01", "2025-02-01", "2025-03-01"]),
        type=pa.timestamp("us"),
    ),
    "active": pa.array([True, False, True], type=pa.bool_()),
})

df_arrow = table.to_pandas(types_mapper=pd.ArrowDtype)

df_default = table.to_pandas()
print("Типы при to_pandas(types_mapper=pd.ArrowDtype):")
print(df_arrow.dtypes)
print("\nТипы при обычном to_pandas():")
print(df_default.dtypes)

def get_external_arrow_table():
    return table
incoming_df = get_external_arrow_table().to_pandas(types_mapper=pd.ArrowDtype)
print("\nСразу готовый Arrow-backed DataFrame из внешнего источника:")
print(incoming_df.info())