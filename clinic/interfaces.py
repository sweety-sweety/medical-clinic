from abc import ABC, abstractmethod
from typing import Any


class Schedulable(ABC):
    """
    Интерфейс для объектов, поддерживающих запись на прием.
    Любой класс, реализующий этот интерфейс, должен реализовать метод schedule_appointment.
    """

    @abstractmethod
    def schedule_appointment(self, patient: Any, date: str, **kwargs) -> Any:
        """
        Записать пациента на прием.

        :param patient: Объект пациента
        :param date: Дата приема в формате "YYYY-MM-DD"
        :param kwargs: Дополнительные параметры (например, тип приема, услуги)
        :return: Объект записи на прием
        """
        pass


class Reportable(ABC):
    """
    Интерфейс для объектов, поддерживающих генерацию отчетов.
    Любой класс, реализующий этот интерфейс, должен реализовать метод generate_report.
    """

    @abstractmethod
    def generate_report(self, **kwargs) -> str:
        """
        Генерирует отчет о приеме или пациентах.

        :param kwargs: Параметры генерации отчета (например, период, пациент, врач)
        :return: Строка с отчетом
        """
        pass
