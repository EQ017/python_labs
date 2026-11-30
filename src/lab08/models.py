from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def check_text(value, name):
    if not isinstance(value, str):
        raise ValueError(f"Поле {name} должно быть строкой")

    value = value.strip()

    if not value:
        raise ValueError(f"Поле {name} не должно быть пустым")

    return value


def check_birthdate(value):
    if not isinstance(value, str):
        raise ValueError("Дата рождения должна быть строкой")

    try:
        birth = date.fromisoformat(value)
    except ValueError:
        raise ValueError("Некорректная дата рождения") from None

    if birth.isoformat() != value:
        raise ValueError("Дата должна иметь формат YYYY-MM-DD")

    if birth > date.today():
        raise ValueError("Дата рождения не может быть в будущем")

    return value


def check_gpa(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("Средний балл должен быть числом")

    if not 0 <= value <= 5:
        raise ValueError("Средний балл должен быть от 0 до 5")

    return float(value)


def make_student(fio, birthdate, group, gpa):
    return {
        "fio": check_text(fio, "fio"),
        "birthdate": check_birthdate(birthdate),
        "group": check_text(group, "group"),
        "gpa": check_gpa(gpa)
    }


def validate_student(rec):
    if not isinstance(rec, dict):
        raise ValueError("Запись студента должна быть словарём")

    if set(rec) != set(STUDENT_FIELDS):
        missing = set(STUDENT_FIELDS) - set(rec)
        extra = set(rec) - set(STUDENT_FIELDS)

        raise ValueError(
            f"Отсутствующие поля: {missing}, лишние поля: {extra}"
        )

    check_text(rec["fio"], "fio")
    check_birthdate(rec["birthdate"])
    check_text(rec["group"], "group")
    check_gpa(rec["gpa"])


def student_age(rec, today=None):
    birth = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()
    elif isinstance(today, str):
        today = date.fromisoformat(check_birthdate(today))
    elif not isinstance(today, date):
        raise ValueError("Некорректный тип даты")

    if today < birth:
        raise ValueError("Указанная дата раньше даты рождения")

    age = today.year - birth.year

    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1

    return age


def years_word(age):
    if 11 <= age % 100 <= 14:
        return "лет"

    if age % 10 == 1:
        return "год"

    if 2 <= age % 10 <= 4:
        return "года"

    return "лет"


def format_student(rec):
    validate_student(rec)

    parts = rec["fio"].split()
    initials = "".join(p[0].upper() + "." for p in parts[1:])
    name = f"{parts[0]} {initials}".strip()

    age = student_age(rec)

    return (
        f"{name} ({rec['group']}), "
        f"{age} {years_word(age)}, GPA {rec['gpa']:.2f}"
    )


def student_to_dict(rec):
    validate_student(rec)
    return rec.copy()


def student_from_dict(d):
    validate_student(d)
    return make_student(**d)


def update_student(rec, **fields):
    validate_student(rec)

    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {key}")

    result = rec.copy()
    result.update(fields)

    return student_from_dict(result)


if __name__ == "__main__":
    s = make_student(
        "Иванов Иван Иванович",
        "2007-09-20",
        "БИВТ-26-6-1",
        4.3
    )

    print("Создан студент:", s)
    print("Форматирование:", format_student(s))

    print("\nПроверка возраста:")
    print(student_age(s, date(2026, 9, 19)))
    print(student_age(s, date(2026, 9, 20)))

    print("\nПроверка преобразования:")
    d = student_to_dict(s)
    restored = student_from_dict(d)

    print("Равенство записей:", s == restored)
    print("Один объект:", s is d)

    print("\nПроверка ошибок:")

    for args in (
        ("Петров Пётр Сергеевич", "2007-02-30", "БИВТ-26-6-1", 4.0),
        ("Сидоров Олег Иванович", "2007-05-14", "БИВТ-26-6-1", 7),
        ("Смирнов Алексей Олегович", "2008-05-01", "БИВТ-26-6-2", "4")
    ):
        try:
            make_student(*args)
        except ValueError as e:
            print("ValueError:", e)

    print("\nДополнительное задание:")

    updated = update_student(s, gpa=4.8)

    print("До обновления:", format_student(s))
    print("После обновления:", format_student(updated))