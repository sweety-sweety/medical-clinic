from typing import Dict, Type
from clinic.patients import Patient

class PatientMeta(type):
    """
    Метакласс для автоматической регистрации всех подклассов Patient
    в реестре. Это позволяет создавать пациентов по имени типа.
    """
    registry: Dict[str, Type[Patient]] = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        if name != "Patient":  # исключаем базовый абстрактный класс
            PatientMeta.registry[name.lower()] = cls
        return cls
