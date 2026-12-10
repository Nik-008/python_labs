# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI

### Цель: реализовать простейшее хранилище данных студентов на основе CSV-файла, отработать CRUD-операции (Create / Read / Update / Delete) и научиться работать с ними через набор функций с общим хранилищем и через консольную утилиту.

---

# Задание A

## group.py
```py
import csv
from pathlib import Path
from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    student_to_dict,
    validate_student,
)

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    """Создаёт CSV-файл с заголовком, если его ещё нет."""
    file_path = Path(path)
    if not file_path.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(file_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=HEADER)
            writer.writeheader()


def load_students(path):
    """Читает всех студентов из CSV-файла и проверяет корректность данных."""
    ensure_storage(path)
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("В файле нет строки-заголовка")
        if list(reader.fieldnames) != list(HEADER):
            raise ValueError("Неверный заголовок CSV-файла")

        students = []
        line_num = 2
        for row in reader:
            if None in row:
                raise ValueError(f"Лишние колонки в строке {line_num}")
            try:
                student = student_from_dict(row)
                students.append(student)
            except (ValueError, TypeError, KeyError) as e:
                raise ValueError(f"Ошибка в строке {line_num}: {e}")
            line_num += 1

    return students


def save_students(path, students):
    """Проверяет список студентов и перезаписывает CSV-файл целиком."""
    for student in students:
        validate_student(student)
    rows_to_write = [student_to_dict(s) for s in students]

    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows_to_write)


def add_student(path, student):
    """Проверяет студента, добавляет в список и перезаписывает CSV-файл."""
    validate_student(student)
    students = load_students(path)
    students.append(student_to_dict(student))
    save_students(path, students)


def list_students(path, sort_by=None):
    """Возвращает список студентов с опциональной сортировкой по fio или gpa."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Неизвестное поле сортировки")

    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])
    return sorted(students, key=lambda s: s["gpa"])


def find_students(path, substr):
    """Ищет студентов по подстроке в ФИО без учёта регистра."""
    students = load_students(path)
    query = substr.casefold()
    return [s for s in students if query in s["fio"].casefold()]


def remove_student(path, fio):
    """Удаляет все записи с указанным ФИО и возвращает количество удалённых."""
    students = load_students(path)
    kept = [s for s in students if s["fio"] != fio]
    removed_count = len(students) - len(kept)

    if removed_count > 0:
        save_students(path, kept)

    return removed_count


def update_student(path, fio, **fields):
    """Обновляет поля первой найденной записи с указанным ФИО."""
    for key in fields:
        if key not in HEADER:
            raise KeyError(f"Неизвестный ключ: {key}")

    students = load_students(path)
    for i in range(len(students)):
        if students[i]["fio"] == fio:
            updated = dict(students[i])
            for key in fields:
                updated[key] = fields[key]
            validate_student(updated)
            students[i] = updated
            save_students(path, students)
            return True

    return False
```

# Задание B

## cli_students.py
```py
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
```

---

# Результаты

### 1. Добавление студента (add)
![](../../images/lab09/01_add.png)

### 2. Вывод полного списка (list)
![](../../images/lab09/02_list.png)

### 3. Сортировка по ФИО (list --sort fio)
![](../../images/lab09/03_sort_fio.png)

### 4. Сортировка по среднему баллу (list --sort gpa)
![](../../images/lab09/04_sort_gpa.png)

### 5. Поиск по подстроке без учёта регистра (find)
![](../../images/lab09/05_find.png)

### 6. Обновление записи (update)
![](../../images/lab09/06_update.png)

### 7. Удаление записи (remove)
![](../../images/lab09/07_remove.png)

## Итоговый файл
![](../../images/lab09/08_final_csv.png)