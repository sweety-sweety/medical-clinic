"""Классы Service и Appointment (агрегация и композиция)."""
from typing import List, Optional
from clinic.patients import Patient
from clinic.doctors import Doctor
from clinic.exceptions import ServiceError


class Service:
    """Дополнительная услуга, которую можно добавить к приему."""
    def __init__(self, name: str, price: float):
        if price is None:
            raise ServiceError("Цена услуги не установлена")
        price = float(price)
        if price <= 0:
            raise ServiceError("Цена услуги должна быть положительной")
        self.name = name
        self.price = price

    def __str__(self) -> str:
        return f"{self.name} ({self.price} ₽)"


class Appointment:
    """
    Класс приема: содержит пациента, врача, дату, диагноз, рецепт и список услуг.
    Использует композицию (doctor, patient) и агрегацию (services).
    """
    def __init__(
        self,
        appointment_id: int,
        patient: Patient,
        doctor: Optional[Doctor],
        date: str,
        diagnosis: Optional[str] = None,
        prescription: Optional[str] = None,
    ):
        self._appointment_id = appointment_id
        self._patient = patient
        self._doctor = doctor
        self._date = date
        self._diagnosis = diagnosis or ""
        self._prescription = prescription or ""
        self._services: List[Service] = []

    @property
    def appointment_id(self) -> int:
        return self._appointment_id

    @property
    def patient(self) -> Patient:
        return self._patient

    @property
    def doctor(self) -> Optional[Doctor]:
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

    def add_service(self, service: Service):
        """Добавляет услугу к приему (агрегация)."""
        if not isinstance(service, Service):
            raise ServiceError("Недопустимая служба")
        self._services.append(service)

    def remove_service(self, service_name: str):
        """Удаляет услуги по имени (если несколько — все совпадающие)."""
        self._services = [s for s in self._services if s.name != service_name]

    def calculate_total(self) -> float:
        """Возвращает суммарную стоимость услуг."""
        return sum(s.price for s in self._services)

    def __str__(self) -> str:
        services_str = ", ".join(str(s) for s in self._services) if self._services else "Нет услуг"
        return (
            f"Прием {self.appointment_id}: Пациент: {self.patient.name}, "
            f"Доктор: {self.doctor.name if self.doctor else 'Не назначен'}, Дата: {self.date}, "
            f"Диагноз: {self.diagnosis or '—'}, Рецепт: {self.prescription or '—'}, Услуги: {services_str}"
        )
