from __future__ import annotations
import json
from pathlib import Path

from src.lab08.models import format_student, student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str | Path) -> None:
    """Сохраняет список записей Student в JSON-файл."""
    data = [student_to_dict(s) for s in students]
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path: str | Path) -> list[dict]:
    """Читает JSON-массив студентов и валидирует каждую запись (политика strict)."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("Ожидается JSON-массив записей студентов")

    students = []
    for idx, item in enumerate(data, start=1):
        try:
            students.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Запись #{idx}: {e}") from e
    return students


if __name__ == "__main__":
    loaded = students_from_json("data/lab08/students_input.json")
    for st in loaded:
        print(format_student(st))
    students_to_json(loaded, "data/lab08/students_output.json")
    print("Сохранено в data/lab08/students_output.json")
