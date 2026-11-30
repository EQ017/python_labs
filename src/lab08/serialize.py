import json
import csv
from pathlib import Path

from src.lab08.models import (
    student_to_dict,
    student_from_dict,
    format_student
)


def students_to_json(students, path):
    data = [student_to_dict(s) for s in students]

    Path(path).parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    if not Path(path).is_file():
        raise FileNotFoundError(f"Файл не найден: {path}")

    with open(path, encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            raise ValueError("Некорректный формат JSON") from None

    if not isinstance(data, list):
        raise ValueError("JSON-файл должен содержать список записей")

    students = []
    errors = []

    for i, item in enumerate(data, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as e:
            errors.append(f"Запись {i}: {e}")

    if errors:
        print(f"Пропущено записей: {len(errors)}")

        for error in errors:
            print(error)

    return students


def students_from_csv(path):
    if not Path(path).is_file():
        raise FileNotFoundError(f"Файл не найден: {path}")

    students = []

    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for i, row in enumerate(reader, start=1):
            try:
                row["gpa"] = float(row["gpa"])
            except (ValueError, KeyError, TypeError):
                raise ValueError(
                    f"Запись {i}: некорректный средний балл"
                ) from None

            try:
                students.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"Запись {i}: {e}") from e

    return students


if __name__ == "__main__":
    print("Чтение корректных записей:")

    students = students_from_json("data/lab08/students_input.json")

    for s in students:
        print(format_student(s))

    students_to_json(students, "data/lab08/students_output.json")

    print("\nСохранено записей:", len(students))

    restored = students_from_json("data/lab08/students_output.json")

    print("Round-trip:", students == restored)

    print("\nЧтение файла с ошибками:")

    good = students_from_json("data/lab08/students_bad.json")

    print("Прочитано корректных записей:", len(good))

    for s in good:
        print(format_student(s))

    print("\nДополнительное задание (CSV):")

    students = students_from_csv("data/lab08/students_input.csv")

    for s in students:
        print(format_student(s))