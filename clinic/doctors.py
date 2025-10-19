from typing import List

class Doctor:
    """Класс врача"""

    def __init__(self, doctor_id: int, name: str, specialty: str):
        self._doctor_id = doctor_id
        self._name = name
        self._specialty = specialty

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

    def __str__(self):
        return f"Доктор: {self.name}, Специальность: {self.specialty}"
