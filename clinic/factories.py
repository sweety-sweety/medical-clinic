from typing import List, Optional
from clinic.patients import Patient, AdultPatient, ChildPatient, SeniorPatient
from clinic.metaclasses import PatientMeta


class PatientFactory:
    """
    Фабрика для создания пациентов разных типов.
    """

    @staticmethod
    def create_patient(
        patient_type: str,
        patient_id: int,
        name: str,
        age: int,
        gender: str,
        extra_info: Optional[dict] = None,
        medical_history: Optional[List[str]] = None
    ) -> Patient:
        """
        Создает пациента указанного типа.

        :param patient_type: Тип пациента ('adult', 'child', 'senior')
        :param patient_id: Идентификатор
        :param name: Имя
        :param age: Возраст
        :param gender: Пол
        :param extra_info: Словарь с дополнительной информацией (occupation, guardian, chronic_conditions)
        :param medical_history: История болезней
        :return: Экземпляр Patient
        """
        extra_info = extra_info or {}
        patient_cls = PatientMeta.registry.get(f"{patient_type}patient")
        if not patient_cls:
            raise ValueError(f"Неизвестный тип пациента: {patient_type}")

        if patient_type.lower() == "adult":
            return patient_cls(patient_id, name, age, gender, extra_info.get("occupation", ""), medical_history)
        elif patient_type.lower() == "child":
            return patient_cls(patient_id, name, age, gender, extra_info.get("guardian", ""), medical_history)
        elif patient_type.lower() == "senior":
            return patient_cls(patient_id, name, age, gender, extra_info.get("chronic_conditions", []), medical_history)
        else:
            raise ValueError(f"Неверный тип пациента: {patient_type}")
