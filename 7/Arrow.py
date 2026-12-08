import pandas as pd
import pyarrow as pa

s_int = pd.Series([10, None, 30, 40], dtype="int64[pyarrow]")
print("Series int64[pyarrow]:")
print(s_int, "\ndtype:", s_int.dtype)

s_arrow_dtype = pd.Series(["a", "b", None], dtype=pd.ArrowDtype(pa.string()))
s_str_pyarrow = pd.Series(["a", "b", None], dtype="string[pyarrow]")
print("\nArrowDtype vs string[pyarrow]:", s_arrow_dtype.dtype, "vs", s_str_pyarrow.dtype)

df = pd.DataFrame({
    "id": pd.Series([1, 2, 3], dtype="int64[pyarrow]"),
    "name": pd.Series(["Аня", "Илья", None], dtype=pd.ArrowDtype(pa.string())),
    "score": pd.Series([4.5, 3.8, 5.0], dtype="float64[pyarrow]"),
})
df.to_parquet("test_arrow.parquet", index=False)
df_back = pd.read_parquet("test_arrow.parquet", dtype_backend="pyarrow")
print("\nПосле чтения из Parquet:")
print(df_back.dtypes)