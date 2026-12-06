
import csv
from pathlib import Path

from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student,
    student_to_dict
)

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)

    if not path.exists():
        save_students(path, [])


def load_students(path) -> list[dict]:
    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(f"Файл не найден: {path}")

    students = []

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != list(HEADER):
            raise ValueError(f"Некорректный заголовок CSV: {reader.fieldnames}")

        for number, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"Строка {number}: лишние столбцы")

            if None in row.values():
                raise ValueError(f"Строка {number}: недостаточно столбцов")

            try:
                row["gpa"] = float(row["gpa"])
                students.append(student_from_dict(row))
            except ValueError as e:
                raise ValueError(f"Строка {number}: {e}") from None

    return students


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    for student in students:
        validate_student(student)

    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student: dict):
    validate_student(student)
    student = student_from_dict(student)

    students = load_students(path)

    for s in students:
        if s["fio"] == student["fio"]:
            raise ValueError("Студент с таким ФИО уже существует")

    students.append(student_to_dict(student))
    save_students(path, students)


def list_students(path, sort_by=None) -> list[dict]:
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестное поле сортировки: {sort_by}")

    students = load_students(path)

    if sort_by is None:
        return students

    return sorted(students, key=lambda s: s[sort_by])


def find_students(path, substr: str) -> list[dict]:
    students = load_students(path)
    substr = substr.casefold()

    return [
        s for s in students
        if substr in s["fio"].casefold()
    ]


def remove_student(path, fio: str) -> int:
    students = load_students(path)

    remaining = [s for s in students if s["fio"] != fio]
    removed = len(students) - len(remaining)

    if removed > 0:
        save_students(path, remaining)

    return removed


def update_student(path, fio: str, **fields) -> bool:
    for key in fields:
        if key not in HEADER:
            raise KeyError(f"Неизвестное поле: {key}")

    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated = student.copy()
            updated.update(fields)

            students[i] = student_from_dict(updated)
            save_students(path, students)

            return True

    return False


def stats(path) -> dict:
    students = load_students(path)
    count = len(students)

    gpa_values = [s["gpa"] for s in students]

    groups = {}

    for student in students:
        group = student["group"]
        groups[group] = groups.get(group, 0) + 1

    top = sorted(
        students,
        key=lambda s: s["gpa"],
        reverse=True
    )[:5]

    return {
        "count": count,
        "min_gpa": min(gpa_values) if count else None,
        "max_gpa": max(gpa_values) if count else None,
        "avg_gpa": sum(gpa_values) / count if count else None,
        "groups": groups,
        "top_5_students": [
            {"fio": s["fio"], "gpa": s["gpa"]}
            for s in top
        ]
    }