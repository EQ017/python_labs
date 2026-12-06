
import argparse
import sys
import json

from src.lab08.models import make_student, format_student

from src.lab09.group import (
    ensure_storage,
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student,
    stats
)

DEFAULT_DB = "data/lab09/students.csv"


def fail(message):
    print(f"Ошибка: {message}", file=sys.stderr)
    raise SystemExit(1)


def print_students(students):
    if not students:
        print("Студенты не найдены")
        return

    for student in students:
        print(format_student(student))


def main():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", default=argparse.SUPPRESS)

    parser = argparse.ArgumentParser(
        description="Управление базой данных студентов"
    )

    parser.add_argument("--db", default=DEFAULT_DB)

    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("add", parents=[common])
    p.add_argument("--fio", required=True)
    p.add_argument("--birthdate", required=True)
    p.add_argument("--group", required=True)
    p.add_argument("--gpa", type=float, required=True)

    p = sub.add_parser("list", parents=[common])
    p.add_argument("--sort", choices=["fio", "gpa"])

    p = sub.add_parser("find", parents=[common])
    p.add_argument("--q", required=True)

    p = sub.add_parser("remove", parents=[common])
    p.add_argument("--fio", required=True)

    p = sub.add_parser("update", parents=[common])
    p.add_argument("--fio", required=True)
    p.add_argument("--gpa", type=float)
    p.add_argument("--group")
    p.add_argument("--birthdate")

    sub.add_parser("stats", parents=[common])

    args = parser.parse_args()

    try:
        ensure_storage(args.db)

        if args.cmd == "add":
            student = make_student(
                args.fio,
                args.birthdate,
                args.group,
                args.gpa
            )

            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.cmd == "list":
            students = list_students(args.db, args.sort)
            print_students(students)

        elif args.cmd == "find":
            students = find_students(args.db, args.q)
            print_students(students)

        elif args.cmd == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено записей: {removed}")

        elif args.cmd == "update":
            fields = {}

            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if args.group is not None:
                fields["group"] = args.group

            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                fail("Не указаны поля для обновления")

            if update_student(args.db, args.fio, **fields):
                print(f"Обновлён: {args.fio}")
            else:
                fail(f"Студент не найден: {args.fio}")

        elif args.cmd == "stats":
            result = stats(args.db)
            print(json.dumps(result, ensure_ascii=False, indent=4))

    except KeyError as e:
        fail(e.args[0])

    except (ValueError, OSError, csv_error()) as e:
        fail(e)


def csv_error():
    import csv
    return csv.Error


if __name__ == "__main__":
    main()