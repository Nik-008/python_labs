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