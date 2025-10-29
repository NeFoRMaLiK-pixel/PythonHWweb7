import argparse
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from models import Teacher, Group, Student, Subject, Grade

engine = create_engine('postgresql://postgres:2002fikyc2002@localhost:5432/postgres')
Session = sessionmaker(bind=engine)
session = Session()

MODEL_MAP = {
    'Teacher': Teacher,
    'Group': Group,
    'Student': Student,
    'Subject': Subject,
    # 'Grade': Grade, # CRUD для Grade обычно не нужен вручную
}

def create_obj(model, args):
    if model == Teacher:
        obj = Teacher(name=args.name)
    elif model == Group:
        obj = Group(name=args.name)
    elif model == Student:
        obj = Student(name=args.name, group_id=args.group_id)
    elif model == Subject:
        obj = Subject(name=args.name, teacher_id=args.teacher_id)
    else:
        print("Создание для этой модели не реализовано.")
        return
    session.add(obj)
    session.commit()
    print(f"Создано: {obj}")

def list_obj(model, args):
    objs = session.query(model).all()
    for obj in objs:
        print(obj)

def update_obj(model, args):
    obj = session.query(model).get(args.id)
    if not obj:
        print("Объект не найден.")
        return
    if args.name:
        obj.name = args.name
    if model == Student and args.group_id:
        obj.group_id = args.group_id
    if model == Subject and args.teacher_id:
        obj.teacher_id = args.teacher_id
    session.commit()
    print(f"Обновлено: {obj}")

def remove_obj(model, args):
    obj = session.query(model).get(args.id)
    if not obj:
        print("Объект не найден.")
        return
    session.delete(obj)
    session.commit()
    print(f"Удалено: {obj}")

def main():
    parser = argparse.ArgumentParser(description="CLI для CRUD операций с БД")
    parser.add_argument('--action', '-a', required=True, choices=['create', 'list', 'update', 'remove'])
    parser.add_argument('--model', '-m', required=True, choices=MODEL_MAP.keys())
    parser.add_argument('--id', type=int, help='ID объекта для update/remove')
    parser.add_argument('--name', '-n', help='Имя (name) для создания/обновления')
    parser.add_argument('--group_id', type=int, help='group_id для Student')
    parser.add_argument('--teacher_id', type=int, help='teacher_id для Subject')
    args = parser.parse_args()

    model = MODEL_MAP[args.model]

    if args.action == 'create':
        create_obj(model, args)
    elif args.action == 'list':
        list_obj(model, args)
    elif args.action == 'update':
        update_obj(model, args)
    elif args.action == 'remove':
        remove_obj(model, args)

if __name__ == '__main__':
    main()