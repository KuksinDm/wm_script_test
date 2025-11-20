from abc import ABC, abstractmethod
from typing import Any, Dict, List


class BaseReport(ABC):
    """Базовый класс для всех типов отчетов."""

    @abstractmethod
    def generate(self, data: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Генерирует отчет на основе данных."""
        pass
