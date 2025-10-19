# factories.py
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
        medical_history = medical_history or []

        # Исправляем поиск в реестре
        patient_type_lower = patient_type.lower()
        patient_cls = None

        # Пробуем разные варианты имен классов
        for cls_name, cls in PatientMeta.registry.items():
            if patient_type_lower in cls_name.lower():
                patient_cls = cls
                break

        if not patient_cls:
            # Если не нашли в реестре, используем прямые классы
            if patient_type_lower == "adult":
                patient_cls = AdultPatient
            elif patient_type_lower == "child":
                patient_cls = ChildPatient
            elif patient_type_lower == "senior":
                patient_cls = SeniorPatient
            else:
                raise ValueError(f"Неизвестный тип пациента: {patient_type}")

        # Создаем пациента в зависимости от типа
        if patient_cls == AdultPatient:
            return patient_cls(patient_id, name, age, gender, extra_info.get("occupation", ""), medical_history)
        elif patient_cls == ChildPatient:
            return patient_cls(patient_id, name, age, gender, extra_info.get("guardian", ""), medical_history)
        elif patient_cls == SeniorPatient:
            return patient_cls(patient_id, name, age, gender, extra_info.get("chronic_conditions", []), medical_history)
        else:
            raise ValueError(f"Неверный тип пациента: {patient_type}")