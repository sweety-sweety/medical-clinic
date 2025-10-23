"""Цепочка обязанностей для обработки запросов на изменение диагноза."""

from abc import ABC, abstractmethod
from typing import Optional


class DiagnosisChangeRequest:
    """Модель запроса на изменение диагноза."""
    def __init__(self, patient_name: str, current_diagnosis: str, new_diagnosis: str, severity: str):
        self.patient_name = patient_name
        self.current_diagnosis = current_diagnosis
        self.new_diagnosis = new_diagnosis
        self.severity = severity  # 'minor', 'medium', 'major'


class Handler(ABC):
    """Абстрактный обработчик цепочки."""
    def __init__(self, next_handler: Optional["Handler"] = None):
        self.next_handler = next_handler

    @abstractmethod
    def handle(self, request: DiagnosisChangeRequest) -> str:
        ...


class DoctorHandler(Handler):
    """Врач одобряет только незначительные изменения ('minor')."""
    def handle(self, request: DiagnosisChangeRequest) -> str:
        if request.severity == "minor":
            return f"Doctor approved change for {request.patient_name}: {request.new_diagnosis}"
        if self.next_handler:
            return self.next_handler.handle(request)
        return f"Doctor cannot approve change for {request.patient_name}"


class DepartmentHeadHandler(Handler):
    """Заведующий отделением одобряет средние изменения ('medium')."""
    def handle(self, request: DiagnosisChangeRequest) -> str:
        if request.severity == "medium":
            return f"Department Head approved change for {request.patient_name}: {request.new_diagnosis}"
        if self.next_handler:
            return self.next_handler.handle(request)
        return f"Department Head cannot approve change for {request.patient_name}"


class ChiefPhysicianHandler(Handler):
    """Главный врач одобряет любые изменения."""
    def handle(self, request: DiagnosisChangeRequest) -> str:
        return f"Chief Physician approved change for {request.patient_name}: {request.new_diagnosis}"
