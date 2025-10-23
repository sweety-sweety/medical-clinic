"""Классы пациентов: базовый абстрактный класс и конкретные подклассы."""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Optional
from clinic.metaclasses import PatientMeta


class Patient(ABC, metaclass=PatientMeta):
    """
    Абстрактный класс пациента.
    Содержит приватные атрибуты и геттеры/сеттеры.
    """

    def __init__(
        self,
        patient_id: int,
        name: str,
        age: int,
        gender: str,
        medical_history: Optional[List[str]] = None,
    ):
        if age < 0:
            from clinic.exceptions import InvalidPatientError
            raise InvalidPatientError("Возраст не может быть отрицательным")
        self._patient_id: int = patient_id
        self._name: str = name
        self._age: int = age
        self._gender: str = gender
        self._medical_history: List[str] = medical_history or []

    @abstractmethod
    def get_medical_history(self) -> str:
        """Возвращает форматированную медицинскую историю."""
        ...

    # Геттеры/сеттеры
    @property
    def patient_id(self) -> int:
        return self._patient_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int):
        if value < 0:
            from clinic.exceptions import InvalidPatientError
            raise InvalidPatientError("Возраст не может быть отрицательным")
        self._age = value

    @property
    def gender(self) -> str:
        return self._gender

    @gender.setter
    def gender(self, value: str):
        self._gender = value

    @property
    def medical_history(self) -> List[str]:
        return self._medical_history

    @medical_history.setter
    def medical_history(self, value: List[str]):
        self._medical_history = value or []

    # Методы сравнения: по возрасту и (при желании) по длине истории
    def __lt__(self, other: "Patient") -> bool:
        if isinstance(other, Patient):
            return self.age < other.age
        return NotImplemented

    def __gt__(self, other: "Patient") -> bool:
        if isinstance(other, Patient):
            return self.age > other.age
        return NotImplemented

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Patient):
            return self.patient_id == other.patient_id
        return NotImplemented

    def __str__(self) -> str:
        return f"Пациент: {self.name}, Возраст: {self.age}"


class AdultPatient(Patient):
    """Взрослый пациент с указанием рода занятий."""

    def __init__(
        self,
        patient_id: int,
        name: str,
        age: int,
        gender: str,
        occupation: str,
        medical_history: Optional[List[str]] = None,
    ):
        super().__init__(patient_id, name, age, gender, medical_history)
        self._occupation = occupation

    @property
    def occupation(self) -> str:
        return self._occupation

    @occupation.setter
    def occupation(self, value: str):
        self._occupation = value

    def get_medical_history(self) -> str:
        return f"Взрослый пациент: {self.name}, Род занятий: {self.occupation}, История: {self.medical_history}"

    def __str__(self) -> str:
        return f"Взрослый пациент: {self.name}, Возраст: {self.age}, Род занятий: {self.occupation}"


class ChildPatient(Patient):
    """Ребенок с опекуном."""

    def __init__(
        self,
        patient_id: int,
        name: str,
        age: int,
        gender: str,
        guardian: str,
        medical_history: Optional[List[str]] = None,
    ):
        super().__init__(patient_id, name, age, gender, medical_history)
        self._guardian = guardian

    @property
    def guardian(self) -> str:
        return self._guardian

    @guardian.setter
    def guardian(self, value: str):
        self._guardian = value

    def get_medical_history(self) -> str:
        return f"Ребенок: {self.name}, Опекун: {self.guardian}, История: {self.medical_history}"

    def __str__(self) -> str:
        return f"Ребенок: {self.name}, Возраст: {self.age}, Опекун: {self.guardian}"


class SeniorPatient(Patient):
    """Пожилой пациент с перечнем хронических заболеваний."""

    def __init__(
        self,
        patient_id: int,
        name: str,
        age: int,
        gender: str,
        chronic_conditions: Optional[List[str]] = None,
        medical_history: Optional[List[str]] = None,
    ):
        super().__init__(patient_id, name, age, gender, medical_history)
        self._chronic_conditions: List[str] = chronic_conditions or []

    @property
    def chronic_conditions(self) -> List[str]:
        return self._chronic_conditions

    @chronic_conditions.setter
    def chronic_conditions(self, value: List[str]):
        self._chronic_conditions = value or []

    def get_medical_history(self) -> str:
        return f"Пожилой пациент: {self.name}, Хронические заболевания: {self.chronic_conditions}, История: {self.medical_history}"

    def __str__(self) -> str:
        return f"Пожилой пациент: {self.name}, Возраст: {self.age}, Хронические заболевания: {self.chronic_conditions}"
