import sqlite3
import pandas as pd

conn = sqlite3.connect("Students.db")
df_students = pd.read_sql("SELECT * FROM Students", conn)
print("Исходные студенты:")
print(df_students)

new_students = pd.DataFrame({
    "Student_id": [101, 102, 103],
    "Student_name": ["Артём", "София", "Максим"],
    "School_id": [1, 1, 1]
})

new_students.to_sql("Students", conn, if_exists="append", index=False)

cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS Cars (
    Car TEXT NOT NULL,
    Student_Id INTEGER NOT NULL
)
""")
conn.commit()

cars_df = pd.DataFrame({
    "Car": ["Toyota Camry", "Kia Rio", "Hyundai Solaris"],
    "Student_Id": [101, 102, 103]
})
cars_df.to_sql("Cars", conn, if_exists="append", index=False)

query = """
SELECT s.Student_name AS Student_Name, c.Car AS Car
FROM Students s
JOIN Cars c ON s.Student_id = c.Student_Id
"""
result_df = pd.read_sql(query, conn)
print("\nРезультат (Student_Name, Car):")
print(result_df)

result_df.to_excel("task2.xlsx", index=False)
print("\nФайл task2.xlsx сохранен.")

conn.close()