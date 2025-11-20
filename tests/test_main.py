import csv
import tempfile
from pathlib import Path
from unittest.mock import patch

import pytest

from src.main import get_report_class, main


def test_get_report_class_valid():
    """Тест получения валидного класса отчета."""
    report_class = get_report_class("performance")
    from src.reports.performance import PerformanceReport

    assert report_class == PerformanceReport


def test_get_report_class_invalid():
    """Тест получения невалидного класса отчета."""
    with pytest.raises(ValueError, match="Отчет 'invalid' не найден"):
        get_report_class("invalid")


def test_main_success():
    """Тест успешного запуска main."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "position", "completed_tasks", "performance"],
        )
        writer.writeheader()
        writer.writerow({
            "name": "Test",
            "position": "Developer",
            "completed_tasks": "10",
            "performance": "4.5",
        })
        temp_path = f.name

    try:
        with patch(
            "sys.argv", ["script", "--files", temp_path, "--report", "performance"]
        ):
            with patch("src.main.print_report") as mock_print:
                main()
                mock_print.assert_called_once()
    finally:
        Path(temp_path).unlink()


def test_main_file_not_found():
    """Тест обработки отсутствующего файла."""
    with patch(
        "sys.argv", ["script", "--files", "nonexistent.csv", "--report", "performance"]
    ):
        with patch("sys.exit") as mock_exit:
            main()
            mock_exit.assert_called_once_with(1)


def test_main_invalid_report():
    """Тест обработки невалидного отчета."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position"])
        writer.writeheader()
        temp_path = f.name

    try:
        with patch("sys.argv", ["script", "--files", temp_path, "--report", "invalid"]):
            with patch("sys.exit") as mock_exit:
                main()
                mock_exit.assert_called_once_with(1)
    finally:
        Path(temp_path).unlink()


def test_main_permission_error():
    """Тест обработки ошибки доступа к файлу."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position"])
        writer.writeheader()
        writer.writerow({"name": "Test", "position": "Dev"})
        temp_path = f.name

    try:
        with patch(
            "sys.argv", ["script", "--files", temp_path, "--report", "performance"]
        ):
            with patch(
                "src.main.read_csv_files",
                side_effect=PermissionError("Нет прав доступа"),
            ):
                with patch("sys.exit") as mock_exit:
                    main()
                    mock_exit.assert_called_once_with(1)
    finally:
        Path(temp_path).unlink()


def test_main_io_error():
    """Тест обработки ошибки ввода-вывода."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position"])
        writer.writeheader()
        writer.writerow({"name": "Test", "position": "Dev"})
        temp_path = f.name

    try:
        with patch(
            "sys.argv", ["script", "--files", temp_path, "--report", "performance"]
        ):
            with patch("src.main.read_csv_files", side_effect=IOError("Ошибка чтения")):
                with patch("sys.exit") as mock_exit:
                    main()
                    mock_exit.assert_called_once_with(1)
    finally:
        Path(temp_path).unlink()
