from src.reports.performance import PerformanceReport


def test_performance_report_single_position():
    """Тест отчета для одной позиции."""
    data = [
        {"position": "Developer", "performance": "4.5"},
        {"position": "Developer", "performance": "4.7"},
        {"position": "Developer", "performance": "4.6"},
    ]

    report = PerformanceReport()
    result = report.generate(data)

    assert len(result) == 1
    assert result[0]["position"] == "Developer"
    assert result[0]["average_performance"] == 4.6


def test_performance_report_multiple_positions():
    """Тест отчета для нескольких позиций."""
    data = [
        {"position": "Backend Developer", "performance": "4.8"},
        {"position": "Frontend Developer", "performance": "4.7"},
        {"position": "Backend Developer", "performance": "4.9"},
        {"position": "Frontend Developer", "performance": "4.6"},
    ]

    report = PerformanceReport()
    result = report.generate(data)

    assert len(result) == 2
    assert result[0]["position"] == "Backend Developer"
    assert result[0]["average_performance"] == 4.85
    assert result[1]["position"] == "Frontend Developer"
    assert result[1]["average_performance"] == 4.65


def test_performance_report_sorting():
    """Тест сортировки отчета по эффективности."""
    data = [
        {"position": "Low", "performance": "4.0"},
        {"position": "High", "performance": "4.9"},
        {"position": "Medium", "performance": "4.5"},
    ]

    report = PerformanceReport()
    result = report.generate(data)

    assert len(result) == 3
    assert result[0]["position"] == "High"
    assert result[1]["position"] == "Medium"
    assert result[2]["position"] == "Low"


def test_performance_report_empty_data():
    """Тест отчета с пустыми данными."""
    data = []
    report = PerformanceReport()
    result = report.generate(data)
    assert len(result) == 0


def test_performance_report_invalid_performance():
    """Тест обработки невалидных значений performance."""
    data = [
        {"position": "Developer", "performance": "4.5"},
        {"position": "Developer", "performance": "invalid"},
        {"position": "Developer", "performance": "4.7"},
        {"position": "Developer", "performance": ""},
    ]

    report = PerformanceReport()
    result = report.generate(data)

    assert len(result) == 1
    assert result[0]["average_performance"] == 4.6


def test_performance_report_missing_fields():
    """Тест обработки отсутствующих полей."""
    data = [
        {"position": "Developer", "performance": "4.5"},
        {"position": "", "performance": "4.7"},
        {"name": "Test"},
    ]

    report = PerformanceReport()
    result = report.generate(data)

    assert len(result) == 1
    assert result[0]["position"] == "Developer"
