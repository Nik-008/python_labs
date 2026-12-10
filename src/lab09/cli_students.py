import argparse
import sys
from src.lab08.models import make_student, format_student
from src.lab09.group import (
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student,
)

def main(argv=None):
    """Разбирает аргументы командной строки и вызывает функции CRUD."""
    parser = argparse.ArgumentParser(
        description="CLI-утилита для управления базой данных студентов"
    )
    parser.add_argument(
        "--db",
        default="data/lab09/students.csv",
        help="Путь к CSV-файлу базы данных",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Команда add
    parser_add = subparsers.add_parser("add", help="Добавить студента")
    parser_add.add_argument("--fio", required=True, help="ФИО студента")
    parser_add.add_argument("--birthdate", required=True, help="Дата рождения")
    parser_add.add_argument("--group", required=True, help="Группа")
    parser_add.add_argument("--gpa", required=True, type=float, help="Средний балл")

    # Команда list
    parser_list = subparsers.add_parser("list", help="Вывести список студентов")
    parser_list.add_argument(
        "--sort",
        choices=("fio", "gpa"),
        default=None,
        help="Поле для сортировки (fio или gpa)",
    )

    # Команда find
    parser_find = subparsers.add_parser("find", help="Найти студентов по подстроке ФИО")
    parser_find.add_argument("--q", required=True, help="Подстрока для поиска")

    # Команда remove
    parser_remove = subparsers.add_parser("remove", help="Удалить студента по ФИО")
    parser_remove.add_argument("--fio", required=True, help="Точное ФИО студента")

    # Команда update
    parser_update = subparsers.add_parser("update", help="Обновить данные студента")
    parser_update.add_argument("--fio", required=True, help="Точное ФИО студента")
    parser_update.add_argument("--birthdate", default=None, help="Новая дата рождения")
    parser_update.add_argument("--group", default=None, help="Новая группа")
    parser_update.add_argument("--gpa", default=None, type=float, help="Новый GPA")

    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, args.sort)
            if not students:
                print("Список студентов пуст")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("Ничего не найдено")
            else:
                for s in students:
                    print(format_student(s))

        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено записей: {removed}")

        elif args.command == "update":
            fields = {}
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if args.group is not None:
                fields["group"] = args.group
            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if not fields:
                raise ValueError("Укажите хотя бы одно поле для обновления")

            if update_student(args.db, args.fio, **fields):
                print("Данные студента обновлены")
            else:
                raise ValueError(f"Студент с ФИО '{args.fio}' не найден")

    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())