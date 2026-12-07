from datetime import datetime
import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///lab.db")
extract_sql = text("""
    SELECT id, name, department, salary, hire_date
    FROM employees
    WHERE salary >= :min_salary
""").bindparams(min_salary=80_000)
df_extracted = pd.read_sql(extract_sql, con=engine)

def get_salary_category(sal: float) -> str:
    if sal < 100_000:
        return "Middle"
    elif sal < 130_000:
        return "Senior"
    return "Lead"
today = datetime.today()
def calc_tenure_years(date_str: str) -> int:
    hire_date = datetime.strptime(str(date_str)[:10], "%Y-%m-%d")
    years = today.year - hire_date.year
    if (today.month, today.day) < (hire_date.month, hire_date.day):
        years -= 1
    return max(years, 0)
df_transformed = df_extracted.copy()
df_transformed["salary_category"] = df_transformed["salary"].apply(get_salary_category)
df_transformed["tenure_years"] = df_transformed["hire_date"].apply(calc_tenure_years)

df_transformed.to_sql("employees_enriched", con=engine, if_exists="replace", index=False)
summary_df = pd.read_sql("""
    SELECT
        department,
        salary_category,
        COUNT(*) AS employees_count,
        ROUND(AVG(salary), 2) AS avg_salary,
        ROUND(AVG(tenure_years), 1) AS avg_tenure_years
    FROM employees_enriched
    GROUP BY department, salary_category
    ORDER BY department, avg_salary DESC
""", con=engine)

print("Обогащенные данные:")
print(df_transformed)
print("\nИтоговая агрегация из таблицы employees_enriched:")
print(summary_df)