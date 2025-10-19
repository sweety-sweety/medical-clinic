# metaclasses.py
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
            # Регистрируем под разными именами для гибкости
            PatientMeta.registry[name.lower()] = cls
            # Также регистрируем без 'patient' в названии
            short_name = name.lower().replace('patient', '')
            if short_name:
                PatientMeta.registry[short_name] = cls
        return cls

    def __init__(cls, name, bases, namespace):
        super().__init__(name, bases, namespace)