import sqlite3
from datetime import datetime

# SQL-скрипт из условия
sql_script = """
DROP TABLE IF EXISTS Teacher;
DROP TABLE IF EXISTS School;

CREATE TABLE School (
    School_Id INTEGER NOT NULL PRIMARY KEY, 
    School_Name TEXT NOT NULL, 
    Place_Count INTEGER NOT NULL
);

INSERT INTO School (School_Id, School_Name, Place_Count) 
VALUES 
    ('1', 'Протон', 200), 
    ('2', 'Преспектива', 300), 
    ('3', 'Спектр', 400), 
    ('4', 'Содружество', 500);

CREATE TABLE Teacher ( 
    Teacher_Id INTEGER NOT NULL PRIMARY KEY, 
    Teacher_Name TEXT NOT NULL, 
    School_Id INTEGER NOT NULL, 
    Joining_Date TEXT NOT NULL, 
    Speciality TEXT NOT NULL, 
    Salary INTEGER NOT NULL,
    Experience INTEGER
);

INSERT INTO Teacher (Teacher_Id, Teacher_Name, School_Id, Joining_Date, Speciality, Salary, Experience) 
VALUES 
    ('101', 'Галина', '1', '2021-2-10', 'Физик', '40000', NULL), 
    ('102', 'Мария', '1', '2018-07-23', 'Химик', '20000', NULL), 
    ('103', 'Ольга', '2', '2022-05-19', 'Информатик', '25000', NULL), 
    ('104', 'Полина', '2', '2017-12-28', 'Физик', '28000', NULL), 
    ('105', 'Лидия', '3', '2015-06-04', 'Информатик', '42000', NULL), 
    ('106', 'Анастасия', '3', '2019-09-11', 'Трудовик', '30000', NULL), 
    ('107', 'Ирина', '4', '2020-08-21', 'Информатик', '32000', NULL), 
    ('108', 'Виктория', '4', '2017-10-17', 'Географ', '30000', NULL);
"""

conn = sqlite3.connect('test.db')
cursor = conn.cursor()
cursor.executescript(sql_script)
conn.commit()
print("1.1 База данных test.db и таблицы успешно созданы.\n")
cursor.execute("SELECT sqlite_version();")
db_version = cursor.fetchone()[0]
print(f"1.2 Версия SQLite: {db_version}\n")
cursor.execute("SELECT Teacher_Id, Joining_Date FROM Teacher")
teachers_dates = cursor.fetchall()

today = datetime.today()

for teacher_id, join_date_str in teachers_dates:
    join_date = datetime.strptime(join_date_str, "%Y-%m-%d")
    experience = today.year - join_date.year - ((today.month, today.day) < (join_date.month, join_date.day))
    cursor.execute("UPDATE Teacher SET Experience = ? WHERE Teacher_Id = ?", (experience, teacher_id))
conn.commit()
print("1.3 Опыт работы успешно рассчитан и обновлен.\n")
print("1.4А Данные по школе")
cursor.execute("SELECT * FROM School")
schools = cursor.fetchall()
for s in schools:
    print(f"ID школы: {s[0]}")
    print(f"Название школы: {s[1]}")
    print(f"Количество мест: {s[2]}\n")

print("1.4А Данные по учителю")
cursor.execute("SELECT * FROM Teacher")
teachers = cursor.fetchall()
for t in teachers:
    print(f"ID Учителя: {t[0]}")
    print(f"Имя учителя: {t[1]}")
    print(f"ID школы: {t[2]}")
    print(f"Дата начала работы: {t[3]}")
    print(f"Специализация: {t[4]}")
    print(f"Зарплата: {t[5]}")
    print(f"Опыт работы: {t[6]} лет\n")
print("1.4Б Объединенные данные")
query_join = """
SELECT 
    Teacher.Teacher_Id, 
    Teacher.Teacher_Name, 
    Teacher.School_Id, 
    School.School_Name, 
    Teacher.Joining_Date, 
    Teacher.Speciality, 
    Teacher.Salary, 
    Teacher.Experience
FROM Teacher
JOIN School ON Teacher.School_Id = School.School_Id
"""
cursor.execute(query_join)
joined_data = cursor.fetchall()

for row in joined_data:
    print(f"ID Учителя: {row[0]}")
    print(f"Имя учителя: {row[1]}")
    print(f"ID школы: {row[2]}")
    print(f"Название школы: {row[3]}")
    print(f"Дата начала работы: {row[4]}")
    print(f"Специализация: {row[5]}")
    print(f"Зарплата: {row[6]}")
    print(f"Опыт работы: {row[7]} лет\n")

conn.close()