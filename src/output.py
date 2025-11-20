from typing import Any, Dict, List

from tabulate import tabulate


def print_report(report_data: List[Dict[str, Any]], report_name: str) -> None:
    """Выводит отчет в консоль в виде таблицы."""
    if not report_data:
        print(f"Отчет '{report_name}': нет данных для отображения")
        return

    headers = list(report_data[0].keys())

    for i, row in enumerate(report_data, start=1):
        row_keys = set(row.keys())
        header_keys = set(headers)
        if row_keys != header_keys:
            missing = header_keys - row_keys
            extra = row_keys - header_keys
            error_msg = f"Несогласованность ключей в строке {i}"
            if missing:
                error_msg += f": отсутствуют ключи {missing}"
            if extra:
                error_msg += f": лишние ключи {extra}"
            raise ValueError(error_msg)

    formatted_headers = [header.replace("_", " ").title() for header in headers]

    rows = [[row[header] for header in headers] for row in report_data]

    print(f"\nОтчет: {report_name}\n")
    print(tabulate(rows, headers=formatted_headers, tablefmt="grid"))
