# ЛР8 – Модель данных без классов: запись Student как словарь, валидация и сериализация

### Цель: научиться описывать модель данных без классов — как словарь с фиксированным набором ключей, — реализовывать функции-конструкторы и валидацию, сериализовывать/десериализовывать записи в JSON.

---

# Задание A (models.py)

```py
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    if not isinstance(fio, str):
        raise ValueError("ФИО должно быть строкой")
    if not fio.strip():
        raise ValueError("ФИО не должно быть пустым")

    if not isinstance(group, str):
        raise ValueError("Группа должна быть строкой")
    if not group.strip():
        raise ValueError("Группа не должна быть пустой")

    if not isinstance(birthdate, str):
        raise ValueError("Дата рождения должна быть строкой в формате YYYY-MM-DD")

    b_str = birthdate.strip()
    if len(b_str) != 10 or b_str[4] != "-" or b_str[7] != "-":
        raise ValueError("Дата рождения должна быть в строгом формате YYYY-MM-DD")

    try:
        b_date = date.fromisoformat(b_str)
    except ValueError:
        raise ValueError("Несуществующая дата рождения")

    if b_date > date.today():
        raise ValueError("Дата рождения не может быть в будущем")

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("GPA должен быть числом")

    gpa_float = float(gpa)
    if gpa_float != gpa_float:
        raise ValueError("GPA не может быть NaN")

    if not (0.0 <= gpa_float <= 5.0):
        raise ValueError("GPA должен быть в диапазоне от 0 до 5")

    return {
        "fio": fio.strip(),
        "birthdate": b_str,
        "group": group.strip(),
        "gpa": gpa_float,
    }


def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("Запись студента должна быть словарем")

    if set(rec.keys()) != set(STUDENT_FIELDS):
        missing = set(STUDENT_FIELDS) - set(rec.keys())
        extra = set(rec.keys()) - set(STUDENT_FIELDS)
        raise ValueError(f"Неверный набор ключей: нет {missing}, лишние {extra}")

    make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])


def student_age(rec, today=None):
    validate_student(rec)
    b_date = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()
    elif isinstance(today, str):
        today = date.fromisoformat(today)

    if not isinstance(today, date):
        raise TypeError("Параметр today должен быть объектом date или строкой YYYY-MM-DD")

    age = today.year - b_date.year
    if (today.month, today.day) < (b_date.month, b_date.day):
        age -= 1
    return age


def format_student(rec):
    validate_student(rec)

    parts = rec["fio"].split()
    surname = parts[0].capitalize()
    initials = "".join([p[0].upper() + "." for p in parts[1:]])

    age = student_age(rec)
    gpa_str = f"{rec['gpa']:.2f}"

    if initials:
        return f"{surname} {initials} ({rec['group']}), {age} лет, GPA {gpa_str}"
    return f"{surname} ({rec['group']}), {age} лет, GPA {gpa_str}"


def student_to_dict(rec):
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": rec["gpa"],
    }


def student_from_dict(d):
    if not isinstance(d, dict):
        raise ValueError("Запись должна быть словарем")

    if set(d.keys()) != set(STUDENT_FIELDS):
        raise ValueError("В словаре должны быть строго ключи fio, birthdate, group, gpa")

    fio = d["fio"]
    birthdate = d["birthdate"]
    group = d["group"]
    gpa = d["gpa"]

    if isinstance(gpa, bool):
        raise ValueError("GPA не может быть логическим значением (bool)")

    try:
        gpa = float(gpa)
    except (TypeError, ValueError):
        raise ValueError("GPA не удалось преобразовать в число")

    return make_student(fio, birthdate, group, gpa)


if __name__ == "__main__":
    student = make_student("морозов артем сергеевич", "2007-05-19", "БИВТ-26-6-1", 4.4)
    print("Создан студент:", student)
    print("Форматирование:", format_student(student))
    print("Возраст:", student_age(student))

    print("\nПопытка создать студента с GPA = 7:")
    try:
        make_student("Волков Денис", "2007-08-21", "БИВТ-26-2", 7)
    except ValueError as e:
        print(f"Перехвачена ожидаемая ошибка: {e}")
```

## Результат

![](../../images/lab08/models_run.png)

# Задание B (serialize.py)

```py
import json
from pathlib import Path
from src.lab08.models import student_to_dict, student_from_dict


def students_to_json(students, path):
    data = [student_to_dict(s) for s in students]

    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    file_path = Path(path)
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("Корневой элемент JSON должен быть списком")

    students = []
    errors = []

    for i in range(len(data)):
        try:
            student = student_from_dict(data[i])
            students.append(student)
        except (ValueError, TypeError, KeyError) as e:
            errors.append(f"Запись №{i + 1}: {e}")

    if errors:
        print("Найдены ошибки при чтении JSON:")
        for err in errors:
            print(" -", err)
        print(f"Пропущено некорректных записей: {len(errors)}")

    return students


if __name__ == "__main__":
    input_file = "data/lab08/samples/students_input.json"
    output_file = "data/lab08/out/students_output.json"
    bad_file = "data/lab08/samples/students_bad.json"

    students = students_from_json(input_file)
    students_to_json(students, output_file)
    print(f"Успешно прочитано и записано студентов: {len(students)}")

    print("\nПроверка файла с ошибками:")
    bad_students = students_from_json(bad_file)
    print(f"Валидных записей из плохого файла: {len(bad_students)}")
```

## Результат

### students_input.json

```json
[
  {
    "fio": "Морозов Артем Сергеевич",
    "birthdate": "2007-05-19",
    "group": "БИВТ-26-6-1",
    "gpa": 4.4
  },
  {
    "fio": "Лебедева Дарья Алексеевна",
    "birthdate": "2006-10-03",
    "group": "БИВТ-26-6-2",
    "gpa": 4.9
  },
  {
    "fio": "Новиков Кирилл Андреевич",
    "birthdate": "2007-02-14",
    "group": "БИВТ-26-6-1",
    "gpa": 3.7
  }
]
```

### students_bad.json

```json
[
  {
    "fio": "Козлов Максим Игоревич",
    "birthdate": "2006-02-30",
    "group": "БИВТ-26-6-1",
    "gpa": 4.2
  },
  {
    "fio": "Зайцева Елизавета Павловна",
    "birthdate": "2006-07-11",
    "group": "БИВТ-26-6-2",
    "gpa": 7.0
  },
  {
    "fio": "",
    "birthdate": "2007-01-20",
    "group": "БИВТ-26-6-1",
    "gpa": 4.0
  },
  {
    "fio": "Соловьев Роман Дмитриевич",
    "birthdate": "2007-09-12",
    "group": "",
    "gpa": 3.5
  },
  {
    "fio": "Белова Алиса Викторовна",
    "birthdate": "2006-11-28",
    "group": "БИВТ-26-6-2",
    "gpa": -0.5
  }
]
```

![](../../images/lab08/serialize_run.png)