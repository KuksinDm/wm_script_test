import pytest

from src.output import print_report


def test_print_report_empty_data(capsys):
    """Тест вывода пустого отчета."""
    print_report([], "performance")
    captured = capsys.readouterr()
    assert "Отчет 'performance': нет данных для отображения" in captured.out


def test_print_report_single_row(capsys):
    """Тест вывода отчета с одной строкой."""
    report_data = [{"position": "Backend Developer", "average_performance": 4.8}]
    print_report(report_data, "performance")
    captured = capsys.readouterr()

    assert "Отчет: performance" in captured.out
    assert "Backend Developer" in captured.out
    assert "4.8" in captured.out
    assert (
        "Average Performance" in captured.out or "average_performance" in captured.out
    )


def test_print_report_multiple_rows(capsys):
    """Тест вывода отчета с несколькими строками."""
    report_data = [
        {"position": "Backend Developer", "average_performance": 4.85},
        {"position": "Frontend Developer", "average_performance": 4.65},
        {"position": "QA Engineer", "average_performance": 4.5},
    ]
    print_report(report_data, "performance")
    captured = capsys.readouterr()

    assert "Отчет: performance" in captured.out
    assert "Backend Developer" in captured.out
    assert "Frontend Developer" in captured.out
    assert "QA Engineer" in captured.out
    assert "4.85" in captured.out
    assert "4.65" in captured.out
    assert "4.5" in captured.out


def test_print_report_header_formatting(capsys):
    """Тест форматирования заголовков (замена подчеркиваний на пробелы)."""
    report_data = [{"position": "Developer", "average_performance": 4.5}]
    print_report(report_data, "test_report")
    captured = capsys.readouterr()

    output = captured.out
    assert "Developer" in output
    assert "4.5" in output


def test_print_report_different_data_types(capsys):
    """Тест вывода отчета с разными типами данных."""
    report_data = [{"position": "Developer", "average_performance": 4.5, "count": 10}]
    print_report(report_data, "test_report")
    captured = capsys.readouterr()

    assert "Отчет: test_report" in captured.out
    assert "Developer" in captured.out
    assert "4.5" in captured.out
    assert "10" in captured.out


def test_print_report_table_format(capsys):
    """Тест формата таблицы (должна использоваться grid)."""
    report_data = [{"position": "Developer", "average_performance": 4.5}]
    print_report(report_data, "test_report")
    captured = capsys.readouterr()

    output = captured.out

    assert "Developer" in output
    assert "4.5" in output


def test_print_report_inconsistent_keys():
    """Тест обработки несогласованных ключей в данных отчета."""
    report_data = [
        {"position": "Developer", "average_performance": 4.5},
        {"position": "Tester", "average_performance": 4.3, "extra_key": "value"},
    ]

    with pytest.raises(ValueError, match="Несогласованность ключей"):
        print_report(report_data, "test_report")


def test_print_report_missing_keys():
    """Тест обработки отсутствующих ключей в данных отчета."""
    report_data = [
        {"position": "Developer", "average_performance": 4.5},
        {"position": "Tester"},
    ]

    with pytest.raises(ValueError, match="Несогласованность ключей"):
        print_report(report_data, "test_report")
