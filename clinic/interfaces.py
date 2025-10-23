"""Интерфейсы Schedulable и Reportable."""

from abc import ABC, abstractmethod
from typing import Any


class Schedulable(ABC):
    """Интерфейс для записи на приём."""

    @abstractmethod
    def schedule_appointment(self, *args, **kwargs) -> Any:
        """Записать пациента на приём."""
        ...


class Reportable(ABC):
    """Интерфейс для генерации отчётов."""

    @abstractmethod
    def generate_report(self, *args, **kwargs) -> str:
        """Сгенерировать отчёт и вернуть его как строку."""
        ...
