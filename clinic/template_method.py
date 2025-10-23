"""Шаблонный метод для процесса записи на прием (онлайн/оффлайн)."""
from abc import ABC, abstractmethod
from clinic.patients import Patient
from clinic.doctors import Doctor
from clinic.appointments import Appointment
from datetime import datetime

def _validate_date_str(date_str: str) -> bool:
    """Проверяет формат даты YYYY-MM-DD и возврат True/False."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except Exception:
        return False


class AppointmentProcess(ABC):
    """
    Базовый шаблонный класс: определяет алгоритм записи:
    1) проверка доступности врача
    2) бронирование приема
    3) подтверждение
    """
    def schedule_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        if not _validate_date_str(date):
            raise ValueError(f"Неверный формат даты: {date}. Ожидается YYYY-MM-DD")
        if not self.check_doctor_availability(doctor, date):
            raise ValueError(f"Врач {doctor.name} недоступен на {date}")
        appointment = self.book_appointment(patient, doctor, date)
        self.confirm_appointment(appointment)
        return appointment

    @abstractmethod
    def check_doctor_availability(self, doctor: Doctor, date: str) -> bool:
        ...

    @abstractmethod
    def book_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        ...

    @abstractmethod
    def confirm_appointment(self, appointment: Appointment):
        ...

class OnlineAppointmentProcess(AppointmentProcess):
    """Онлайн-запись — имитация проверки и брони."""
    def check_doctor_availability(self, doctor: Doctor, date: str) -> bool:
        print(f"[Online] Проверка доступности врача {doctor.name} на {date}")
        return True

    def book_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        print(f"[Online] Бронирование: {patient.name} → {doctor.name} на {date}")
        return Appointment(appointment_id=1, patient=patient, doctor=doctor, date=date)

    def confirm_appointment(self, appointment: Appointment):
        print(f"[Online] Подтверждение приёма {appointment.appointment_id} для {appointment.patient.name}")


class OfflineAppointmentProcess(AppointmentProcess):
    """Оффлайн-запись (лично)."""
    def check_doctor_availability(self, doctor: Doctor, date: str) -> bool:
        print(f"[Offline] Проверка доступности врача {doctor.name} на {date}")
        return True

    def book_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        print(f"[Offline] Создание оффлайн-записи: {patient.name} → {doctor.name} на {date}")
        return Appointment(appointment_id=1, patient=patient, doctor=doctor, date=date)

    def confirm_appointment(self, appointment: Appointment):
        print(f"[Offline] Подтверждение оффлайн-приёма {appointment.appointment_id} для {appointment.patient.name}")
