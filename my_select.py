from sqlalchemy import func, desc
from models import Student, Grade, Subject, Teacher, Group
from sqlalchemy.orm import Session

# 1. Топ-5 студентов с самым высоким средним баллом по всем предметам
def select_1(db: Session):
    return (
        db.query(Student.name, func.avg(Grade.grade).label('avg_grade'))
        .join(Grade, Grade.student_id == Student.id)
        .group_by(Student.id)
        .order_by(desc('avg_grade'))
        .limit(5)
        .all()
    )

# 2. Студент с самым высоким средним баллом по определенному предмету
def select_2(db: Session, subject_id: int):
    return (
        db.query(Student.name, func.avg(Grade.grade).label('avg_grade'))
        .join(Grade, Grade.student_id == Student.id)
        .filter(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(desc('avg_grade'))
        .first()
    )

# 3. Средний балл в каждой группе по определенному предмету
def select_3(db: Session, subject_id: int):
    return (
        db.query(Group.name, func.avg(Grade.grade).label('avg_grade'))
        .join(Student, Student.group_id == Group.id)
        .join(Grade, Grade.student_id == Student.id)
        .filter(Grade.subject_id == subject_id)
        .group_by(Group.id)
        .all()
    )

# 4. Средний балл по всем оценкам (по всей базе)
def select_4(db: Session):
    return db.query(func.avg(Grade.grade)).scalar()

# 5. Какие курсы (предметы) читает определённый преподаватель
def select_5(db: Session, teacher_id: int):
    return db.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()

# 6. Список студентов в определённой группе
def select_6(db: Session, group_id: int):
    return db.query(Student.name).filter(Student.group_id == group_id).all()

# 7. Оценки студентов в определённой группе по определённому предмету
def select_7(db: Session, group_id: int, subject_id: int):
    return (
        db.query(Student.name, Grade.grade)
        .join(Grade, Grade.student_id == Student.id)
        .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
        .all()
    )

# 8. Средний балл, который ставит преподаватель по всем своим предметам
def select_8(db: Session, teacher_id: int):
    return (
        db.query(func.avg(Grade.grade))
        .join(Subject, Subject.id == Grade.subject_id)
        .filter(Subject.teacher_id == teacher_id)
        .scalar()
    )

# 9. Курсы, которые посещает определённый студент
def select_9(db: Session, student_id: int):
    return (
        db.query(Subject.name)
        .join(Grade, Grade.subject_id == Subject.id)
        .filter(Grade.student_id == student_id)
        .distinct()
        .all()
    )

# 10. Курсы, которые студенту читает конкретный преподаватель
def select_10(db: Session, student_id: int, teacher_id: int):
    return (
        db.query(Subject.name)
        .join(Grade, Grade.subject_id == Subject.id)
        .filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
        .distinct()
        .all()
    )
