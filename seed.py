from faker import Faker
import random
from datetime import date, timedelta
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, text
from models import Base, Student, Group, Teacher, Subject, Grade

engine = create_engine('postgresql://postgres:2002fikyc2002@localhost:5432/postgres')
Session = sessionmaker(bind=engine)
session = Session()
fake = Faker()

Base.metadata.create_all(engine)

# Очистка таблиц
session.query(Grade).delete()
session.query(Student).delete()
session.query(Subject).delete()
session.query(Teacher).delete()
session.query(Group).delete()
session.commit()

# Сброс автоинкремента для всех таблиц
for table in ['students', 'groups', 'teachers', 'subjects', 'grades']:
    session.execute(text(f"ALTER SEQUENCE {table}_id_seq RESTART WITH 1"))
session.commit()

# 3 группы
groups = [Group(name=f"Группа {i+1}") for i in range(3)]
session.add_all(groups)
session.commit()

# 4 преподавателя
teachers = [Teacher(name=fake.name()) for _ in range(5)]
session.add_all(teachers)
session.commit()

# 6 предметов с фиксированными названиями
subject_names = [
    "Mathematics",
    "Fisics",
    "Chemistry",
    "History",
    "Literature",
    "Information Technology"
]
subjects = [
    Subject(name=name, teacher=random.choice(teachers))
    for name in subject_names
]
session.add_all(subjects)
session.commit()

# 40 студентов
students = [Student(name=fake.name(), group=random.choice(groups)) for _ in range(40)]
session.add_all(students)
session.commit()

# 20 оценок у каждого студента по каждому предмету
for student in students:
    for subject in subjects:
        for _ in range(20):
            grade = Grade(
                student=student,
                subject=subject,
                grade=round(random.uniform(3, 5), 2),
                date_received=fake.date_between(start_date='-1y', end_date='today')
            )
            session.add(grade)
session.commit()
