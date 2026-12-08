from __future__ import annotations
from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def validate_student(rec: dict) -> None:
    """Проверяет набор ключей и корректность всех полей записи Student."""
    if not isinstance(rec, dict):
        raise ValueError(f"student: ожидался словарь, получено {rec!r}")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError(
            f"student: ожидались ключи {STUDENT_FIELDS}, получено {tuple(rec.keys())}"
        )

    fio = rec["fio"]
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError(f"fio: ожидалась непустая строка, получено {fio!r}")

    group = rec["group"]
    if not isinstance(group, str) or not group.strip():
        raise ValueError(f"group: ожидалась непустая строка, получено {group!r}")

    birthdate = rec["birthdate"]
    if (
        not isinstance(birthdate, str)
        or len(birthdate) != 10
        or birthdate[4] != "-"
        or birthdate[7] != "-"
    ):
        raise ValueError(
            f"birthdate: ожидалась строка ГГГГ-ММ-ДД, получено {birthdate!r}"
        )
    bdate = date.fromisoformat(birthdate)
    if bdate > date.today():
        raise ValueError(
            f"birthdate: дата не может быть в будущем, получено {birthdate!r}"
        )

    gpa = rec["gpa"]
    if type(gpa) not in (int, float):
        raise ValueError(f"gpa: ожидалось число, получено {gpa!r}")
    if not (0 <= gpa <= 5):
        raise ValueError(f"gpa: ожидалось значение 0..5, получено {gpa!r}")


def make_student(fio: str, birthdate: str, group: str, gpa: float) -> dict:
    """Создаёт и валидирует словарь студента."""
    rec = {
        "fio": fio,
        "birthdate": birthdate,
        "group": group,
        "gpa": gpa,
    }
    validate_student(rec)
    rec["gpa"] = float(rec["gpa"])
    return rec


def student_age(rec: dict, today: date | None = None) -> int:
    """Возвращает полное число лет студента на дату today."""
    bdate = date.fromisoformat(rec["birthdate"])
    if today is None:
        today = date.today()
    age = today.year - bdate.year
    if (today.month, today.day) < (bdate.month, bdate.day):
        age -= 1
    return age


def format_student(rec: dict) -> str:
    """Форматирует запись студента в строку вида 'Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30'."""
    parts = rec["fio"].split()
    if len(parts) >= 3:
        short_fio = f"{parts[0]} {parts[1][0]}.{parts[2][0]}."
    elif len(parts) == 2:
        short_fio = f"{parts[0]} {parts[1][0]}."
    else:
        short_fio = parts[0]
    age = student_age(rec)
    return f"{short_fio} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    """Валидирует запись и возвращает её новую копию для сериализации."""
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": float(rec["gpa"]),
    }


def student_from_dict(d: dict) -> dict:
    """Создаёт и валидирует запись студента из словаря."""
    if not isinstance(d, dict):
        raise ValueError(f"student: ожидался словарь, получено {d!r}")
    if set(d) != set(STUDENT_FIELDS):
        raise ValueError(
            f"student: ожидались ключи {STUDENT_FIELDS}, получено {tuple(d.keys())}"
        )
    gpa = d["gpa"]
    if type(gpa) is int:
        gpa = float(gpa)
    return make_student(d["fio"], d["birthdate"], d["group"], gpa)
