"""PatientFactory — фабрика для создания пациентов по типу."""

from typing import Optional, List
from clinic.metaclasses import PatientMeta
from clinic.patients import Patient  # импорт типа для аннотаций


class PatientFactory:
    """
    Создает пациентов по строковому типу:
    'adult', 'child', 'senior' — возвращает соответствующие классы, зарегистрированные метаклассом.
    """

    @staticmethod
    def create_patient(
        patient_type: str,
        patient_id: int,
        name: str,
        age: int,
        gender: str,
        extra_info: Optional[dict] = None,
        medical_history: Optional[List[str]] = None,
    ) -> Patient:
        extra_info = extra_info or {}
        key = f"{patient_type}patient"
        cls = PatientMeta.registry.get(key)
        if cls is None:
            raise ValueError(f"Неизвестный тип пациента: {patient_type}")

        patient_type_lower = patient_type.lower()
        if patient_type_lower == "adult":
            return cls(patient_id, name, age, gender, extra_info.get("occupation", ""), medical_history)
        elif patient_type_lower == "child":
            return cls(patient_id, name, age, gender, extra_info.get("guardian", ""), medical_history)
        elif patient_type_lower == "senior":
            return cls(patient_id, name, age, gender, extra_info.get("chronic_conditions", []), medical_history)
        else:
            raise ValueError(f"Неверный тип пациента: {patient_type}")
