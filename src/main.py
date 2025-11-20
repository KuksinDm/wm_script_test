import argparse
import sys

from .output import print_report
from .reader import read_csv_files
from .reports.performance import PerformanceReport


def get_report_class(report_name: str):
    """Возвращает класс отчета по его названию."""
    reports = {
        "performance": PerformanceReport,
    }

    if report_name not in reports:
        available = ", ".join(reports.keys())
        raise ValueError(
            f"Отчет '{report_name}' не найден. Доступные отчеты: {available}"
        )

    return reports[report_name]


def main():
    """Главная функция для запуска скрипта."""
    parser = argparse.ArgumentParser(
        description="Анализ эффективности работы разработчиков"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV файлам с данными (можно указать несколько)",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Название отчета для генерации",
    )

    args = parser.parse_args()

    try:
        data = read_csv_files(args.files)

        report_class = get_report_class(args.report)

        report = report_class()
        report_data = report.generate(data)

        print_report(report_data, args.report)

    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except PermissionError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Неожиданная ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
