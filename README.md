# Анализ эффективности работы разработчиков

Скрипт для обработки CSV-файлов с данными о закрытых задачах и формирования отчетов об эффективности работы разработчиков.

## Описание

Скрипт читает один или несколько CSV-файлов с данными о сотрудниках и формирует отчеты. В текущей версии доступен отчет `performance`, который показывает среднюю эффективность работы по каждой позиции (среднее арифметическое по колонке `performance`), отсортированный по эффективности.

## Требования

- Python >= 3.12
- `uv` (менеджер пакетов) - [инструкция по установке](https://github.com/astral-sh/uv#installation)

## Установка

Проект использует `uv` для управления зависимостями. 

Установите зависимости:
```bash
uv sync
```

Эта команда:
- Создаст виртуальное окружение в `.venv` (если его еще нет)
- Установит все зависимости проекта

**Примечание:** Виртуальное окружение создается, но не активируется автоматически.
```bash
source .venv/bin/activate  # Linux/Mac
# или
.venv\Scripts\activate  # Windows
```

Эта команда:
- Создаст виртуальное окружение (если его еще нет)
- Установит все зависимости проекта

**Альтернатива:** Если вы предпочитаете использовать стандартный `venv`:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# или
.venv\Scripts\activate  # Windows
pip install -e .
```

Но рекомендуется использовать `uv run` для запуска команд, так как он автоматически использует правильное окружение.

## Использование

Запуск скрипта:

```bash
uv run python -m src.main --files data/employees1.csv data/employees2.csv --report performance
```

Или через Python:

```bash
python -m src.main --files data/employees1.csv data/employees2.csv --report performance
```

### Параметры

- `--files` - пути к CSV файлам с данными (можно указать несколько файлов через пробел). Можно использовать абсолютные или относительные пути. В примерах ниже используются относительные пути от корня проекта.
- `--report` - название отчета для генерации (доступен: `performance`)

### Формат данных

CSV файлы должны содержать следующие колонки:
- `name` - имя сотрудника
- `position` - позиция/должность
- `completed_tasks` - количество выполненных задач
- `performance` - эффективность (числовое значение)
- `skills` - навыки
- `team` - команда
- `experience_years` - опыт работы в годах

## Примеры запуска

### Один файл

```bash
uv run python -m src.main --files data/employees1.csv --report performance
```
или

```bash
python -m src.main --files data/employees1.csv --report performance
```

![Запуск скрипта с одним файлом](screenshots/example_run_one_file.png)

### Несколько файлов

```bash
uv run python -m src.main --files data/employees1.csv data/employees2.csv --report performance
```
или

```bash
python -m src.main --files data/employees1.csv data/employees2.csv --report performance
```

![Запуск скрипта с несколькими файлами](screenshots/example_run_two_files.png)

**Примечание:** В примерах выше используются относительные пути от корня проекта (`data/employees1.csv`). Вы можете указать любой путь к CSV файлу - абсолютный (например, `/home/user/data.csv` или `C:\Users\user\data.csv`) или относительный от текущей директории. При запуске скрипта из другой директории используйте соответствующие пути к файлам.

## Добавление новых отчетов

Архитектура проекта позволяет легко добавлять новые типы отчетов:

1. Создайте новый класс в `src/reports/`, наследующийся от `BaseReport`
2. Реализуйте метод `generate()`, который принимает список словарей с данными и возвращает список словарей с результатами отчета
3. Зарегистрируйте отчет в функции `get_report_class()` в `src/main.py`

Пример:

```python
# src/reports/new_report.py
from .base import BaseReport

class NewReport(BaseReport):
    def generate(self, data):
        # Ваша логика генерации отчета
        return report_data
```

Затем добавьте в `src/main.py`:

```python
reports = {
    "performance": PerformanceReport,
    "new_report": NewReport,  # Новый отчет
}
```

## Тестирование

Запуск тестов:

```bash
uv run pytest
```

Или через Python (если виртуальное окружение активировано):

```bash
pytest
```

![Запуск тестов](screenshots/example_tests.png)

С покрытием кода:

```bash
uv run pytest --cov=src --cov-report=term-missing
```

Или:

```bash
pytest --cov=src --cov-report=term-missing
```

![Запуск тестов с покрытием кода](screenshots/example_tests_with_coverage.png)

## Структура проекта

```
wm_script_test/
├── data/              # CSV файлы с данными
├── src/               # Исходный код
│   ├── main.py       # Точка входа
│   ├── reader.py     # Чтение CSV файлов
│   ├── output.py     # Вывод отчетов
│   └── reports/       # Модули отчетов
│       ├── base.py   # Базовый класс
│       └── performance.py  # Отчет performance
└── tests/            # Тесты
```
