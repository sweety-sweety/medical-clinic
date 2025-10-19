from abc import ABC, abstractmethod
from typing import Optional


class DiagnosisChangeRequest:
    """
    Запрос на изменение диагноза.
    """
    def __init__(self, patient_name: str, current_diagnosis: str, new_diagnosis: str, severity: str):
        self.patient_name = patient_name
        self.current_diagnosis = current_diagnosis
        self.new_diagnosis = new_diagnosis
        self.severity = severity  # 'minor', 'medium', 'major'


class Handler(ABC):
    """
    Абстрактный обработчик цепочки.
    """
    def __init__(self, next_handler: Optional['Handler'] = None):
        self.next_handler = next_handler

    @abstractmethod
    def handle(self, request: DiagnosisChangeRequest) -> str:
        pass


class DoctorHandler(Handler):
    """
    Врач может одобрить только незначительные изменения ('minor').
    """
    def handle(self, request: DiagnosisChangeRequest) -> str:
        if request.severity == 'minor':
            return f"Doctor approved change for {request.patient_name}: {request.new_diagnosis}"
        elif self.next_handler:
            return self.next_handler.handle(request)
        else:
            return f"Doctor cannot approve change for {request.patient_name}"


class DepartmentHeadHandler(Handler):
    """
    Заведующий отделением может одобрить изменения средней тяжести ('medium').
    """
    def handle(self, request: DiagnosisChangeRequest) -> str:
        if request.severity == 'medium':
            return f"Department Head approved change for {request.patient_name}: {request.new_diagnosis}"
        elif self.next_handler:
            return self.next_handler.handle(request)
        else:
            return f"Department Head cannot approve change for {request.patient_name}"


class ChiefPhysicianHandler(Handler):
    """
    Главный врач может одобрить любое изменение ('major' или любое другое).
    """
    def handle(self, request: DiagnosisChangeRequest) -> str:
        return f"Chief Physician approved change for {request.patient_name}: {request.new_diagnosis}"
