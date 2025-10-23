"""Метакласс для автоматической регистрации подклассов Patient."""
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
        if name != "Patient":
            PatientMeta.registry[name.lower()] = cls
        return cls
