from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from my_select import select_1, select_2, select_3, select_4, select_5, select_6, select_7, select_8, select_9, select_10

engine = create_engine('postgresql://postgres:2002fikyc2002@localhost:5432/postgres')
Session = sessionmaker(bind=engine)
session = Session()

# Пример вызова:
print("Топ-5 студентов по среднему баллу:", select_1(session))
print("Лучший студент по предмету 1:", select_2(session, 1))
print("Средний балл по группам по предмету 1:", select_3(session, 1))
print("Средний балл по всем оценкам:", select_4(session))
print("Курсы преподавателя 1:", select_5(session, 1))
print("Студенты группы 1:", select_6(session, 1))
print("Оценки студентов группы 1 по предмету 1:", select_7(session, 1, 1))
print("Средний балл преподавателя 1:", select_8(session, 1))
print("Курсы студента 1:", select_9(session, 1))
print("Курсы студента 1 у преподавателя 1:", select_10(session, 1, 1))