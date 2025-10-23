# clinic/metaclasses.py

"""
Метакласс для автоматической регистрации подклассов Patient.

Важно: метакласс наследуется от ABCMeta, чтобы не было конфликта с абстрактным базовым классом (ABC).
"""

from typing import Dict, Type
from abc import ABCMeta

class PatientMeta(ABCMeta):
    """
    Метакласс, регистрирующий все подклассы Patient.
    Ключ — имя класса в нижнем регистре, например 'adultpatient'.
    """
    registry: Dict[str, Type] = {}

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        # Регистрируем подклассы (пропускаем сам Patient)
        if name != "Patient":
            PatientMeta.registry[name.lower()] = cls
        return cls
