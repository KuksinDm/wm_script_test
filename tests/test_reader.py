import csv
import tempfile
from pathlib import Path

import pytest

from src.reader import read_csv_files


def test_read_single_csv_file():
    """Тест чтения одного CSV файла."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "position", "completed_tasks", "performance"],
        )
        writer.writeheader()
        writer.writerow({
            "name": "Test User",
            "position": "Developer",
            "completed_tasks": "10",
            "performance": "4.5",
        })
        temp_path = f.name

    try:
        data = read_csv_files([temp_path])
        assert len(data) == 1
        assert data[0]["name"] == "Test User"
        assert data[0]["position"] == "Developer"
    finally:
        Path(temp_path).unlink()


def test_read_multiple_csv_files():
    """Тест чтения нескольких CSV файлов."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f1:
        writer1 = csv.DictWriter(
            f1,
            fieldnames=["name", "position", "performance"],
        )
        writer1.writeheader()
        writer1.writerow({"name": "User1", "position": "Dev1", "performance": "4.5"})
        temp_path1 = f1.name

    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f2:
        writer2 = csv.DictWriter(
            f2,
            fieldnames=["name", "position", "performance"],
        )
        writer2.writeheader()
        writer2.writerow({"name": "User2", "position": "Dev2", "performance": "4.7"})
        temp_path2 = f2.name

    try:
        data = read_csv_files([temp_path1, temp_path2])
        assert len(data) == 2
        assert data[0]["name"] == "User1"
        assert data[1]["name"] == "User2"
    finally:
        Path(temp_path1).unlink()
        Path(temp_path2).unlink()


def test_read_nonexistent_file():
    """Тест обработки несуществующего файла."""
    with pytest.raises(FileNotFoundError):
        read_csv_files(["nonexistent_file.csv"])


def test_read_empty_file():
    """Тест обработки пустого файла."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position"])
        writer.writeheader()
        temp_path = f.name

    try:
        with pytest.raises(ValueError, match="Файл пуст"):
            read_csv_files([temp_path])
    finally:
        Path(temp_path).unlink()


def test_read_file_io_error(monkeypatch):
    """Тест обработки ошибки ввода-вывода при чтении файла."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        writer = csv.DictWriter(f, fieldnames=["name", "position"])
        writer.writeheader()
        writer.writerow({"name": "Test", "position": "Dev"})
        temp_path = f.name

    def mock_open(*args, **kwargs):
        raise IOError("Ошибка чтения файла")

    try:
        from unittest.mock import patch

        with patch("builtins.open", side_effect=mock_open):
            with pytest.raises(IOError, match="Ошибка чтения файла"):
                read_csv_files([temp_path])
    finally:
        Path(temp_path).unlink()
