import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///lab.db")
employees_df = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "name": ["Анна", "Борис", "Вера", "Глеб", "Дарья"],
    "department": ["IT", "HR", "IT", "Finance", "IT"],
    "salary": [120000, 75000, 145000, 95000, 110000],
    "hire_date": ["2021-03-15", "2019-07-01", "2023-01-10", "2020-11-20", "2022-05-05"]
})
employees_df.to_sql("employees", con=engine, if_exists="replace", index=False)

df_from_table = pd.read_sql_table("employees", con=engine)
print("Через read_sql_table:")
print(df_from_table)

df_from_query = pd.read_sql_query(
    "SELECT id, name, salary FROM employees WHERE salary > 100000",
    con=engine
)
print("\nЧерез read_sql_query (зарплата > 100000):")
print(df_from_query)