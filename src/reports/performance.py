from collections import defaultdict
from typing import Any, Dict, List

from .base import BaseReport


class PerformanceReport(BaseReport):

    def generate(self, data: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Генерирует отчет по эффективности."""
        position_performance = defaultdict(list)

        for employee in data:
            position = employee.get("position", "").strip()
            performance_str = employee.get("performance", "").strip()

            if not position or not performance_str:
                continue

            try:
                performance = float(performance_str)
                position_performance[position].append(performance)
            except (ValueError, TypeError):
                continue

        report_data = []
        for position, performances in position_performance.items():
            avg_performance = sum(performances) / len(performances)
            report_data.append({
                "position": position,
                "average_performance": round(avg_performance, 2),
            })

        report_data.sort(key=lambda x: x["average_performance"], reverse=True)

        return report_data
