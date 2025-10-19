from typing import List, Optional
from clinic.patients import Patient
from clinic.doctors import Doctor

class Service:
    """Дополнительная услуга, которая может быть добавлена к приему"""

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} ({self.price} ₽)"


class Appointment:
    """Класс приема пациента у врача"""

    def __init__(self, appointment_id: int, patient: Patient, doctor: Doctor, date: str,
                 diagnosis: Optional[str] = None, prescription: Optional[str] = None):
        self._appointment_id = appointment_id
        self._patient = patient
        self._doctor = doctor  # композиция: врач - часть приема
        self._date = date
        self._diagnosis = diagnosis
        self._prescription = prescription
        self._services: List[Service] = []  # агрегация: услуги могут добавляться позже

    @property
    def appointment_id(self) -> int:
        return self._appointment_id

    @property
    def patient(self) -> Patient:
        return self._patient

    @property
    def doctor(self) -> Doctor:
        return self._doctor

    @property
    def date(self) -> str:
        return self._date

    @property
    def diagnosis(self) -> str:
        return self._diagnosis

    @diagnosis.setter
    def diagnosis(self, value: str):
        self._diagnosis = value

    @property
    def prescription(self) -> str:
        return self._prescription

    @prescription.setter
    def prescription(self, value: str):
        self._prescription = value

    @property
    def services(self) -> List[Service]:
        return self._services

    # Методы работы с услугами
    def add_service(self, service: Service):
        """Добавляет услугу к приему"""
        self._services.append(service)

    def remove_service(self, service_name: str):
        """Удаляет услугу по имени"""
        self._services = [s for s in self._services if s.name != service_name]

    def calculate_total(self) -> float:
        """Считает общую стоимость всех услуг"""
        return sum(service.price for service in self._services)

    def __str__(self):
        services_str = ', '.join(str(s) for s in self._services) if self._services else "Нет услуг"
        return (f"Прием {self.appointment_id}: Пациент: {self.patient.name}, "
                f"Доктор: {self.doctor.name}, Дата: {self.date}, "
                f"Диагноз: {self.diagnosis}, Рецепт: {self.prescription}, Услуги: {services_str}")
