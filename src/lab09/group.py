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