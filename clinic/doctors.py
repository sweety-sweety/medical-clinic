"""Класс Doctor — информация о враче (используется в композиции)."""

from typing import Optional


class Doctor:
    """
    Представляет врача.
    """

    def __init__(self, doctor_id: int, name: str, specialty: str, contact: Optional[str] = None):
        self._doctor_id = doctor_id
        self._name = name
        self._specialty = specialty
        self._contact = contact

    @property
    def doctor_id(self) -> int:
        return self._doctor_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value

    @property
    def specialty(self) -> str:
        return self._specialty

    @specialty.setter
    def specialty(self, value: str):
        self._specialty = value

    @property
    def contact(self) -> Optional[str]:
        return self._contact

    @contact.setter
    def contact(self, value: str):
        self._contact = value

    def __str__(self) -> str:
        return f"Доктор: {self.name}, Специальность: {self.specialty}"
