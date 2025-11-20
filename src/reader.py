import csv
from pathlib import Path
from typing import Dict, List


def read_csv_files(file_paths: List[str]) -> List[Dict[str, str]]:
    """Читает данные из одного или нескольких CSV файлов."""
    all_employees = []

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {file_path}")

        if not path.is_file():
            raise ValueError(f"Путь не является файлом: {file_path}")

        try:
            with open(path, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                rows = list(reader)

                if not rows:
                    raise ValueError(f"Файл пуст: {file_path}")

                all_employees.extend(rows)
        except PermissionError:
            raise PermissionError(f"Нет прав доступа к файлу: {file_path}")
        except IOError as e:
            raise IOError(f"Ошибка чтения файла {file_path}: {e}")

    return all_employees
