from abc import ABC, abstractmethod
from clinic.patients import Patient
from clinic.doctors import Doctor
from clinic.appointments import Appointment


class AppointmentProcess(ABC):
    """
    Базовый класс для шаблонного метода записи на прием.
    Определяет общую структуру процесса.
    """

    def schedule_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        """
        Шаблонный метод для записи на прием.
        Последовательность шагов:
        1. Проверка доступности врача
        2. Запись на прием
        3. Подтверждение записи
        """
        if not self.check_doctor_availability(doctor, date):
            raise ValueError(f"Врач {doctor.name} недоступен на {date}")
        appointment = self.book_appointment(patient, doctor, date)
        self.confirm_appointment(appointment)
        return appointment

    @abstractmethod
    def check_doctor_availability(self, doctor: Doctor, date: str) -> bool:
        """Проверка доступности врача"""
        pass

    @abstractmethod
    def book_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        """Запись пациента на прием"""
        pass

    @abstractmethod
    def confirm_appointment(self, appointment: Appointment):
        """Подтверждение записи"""
        pass


class OnlineAppointmentProcess(AppointmentProcess):
    """
    Онлайн-запись на прием
    """

    def check_doctor_availability(self, doctor: Doctor, date: str) -> bool:
        # В реальной системе здесь проверка через базу данных
        print(f"[Online] Проверка доступности врача {doctor.name} на {date}")
        return True

    def book_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        print(f"[Online] Запись {patient.name} на онлайн-прием к {doctor.name} на {date}")
        return Appointment(appointment_id=1, patient=patient, doctor=doctor, date=date)

    def confirm_appointment(self, appointment: Appointment):
        print(f"[Online] Подтверждение онлайн-приема {appointment.appointment_id} для {appointment.patient.name}")


class OfflineAppointmentProcess(AppointmentProcess):
    """
    Оффлайн-запись на прием (лично в клинике)
    """

    def check_doctor_availability(self, doctor: Doctor, date: str) -> bool:
        print(f"[Offline] Проверка доступности врача {doctor.name} на {date}")
        return True

    def book_appointment(self, patient: Patient, doctor: Doctor, date: str) -> Appointment:
        print(f"[Offline] Запись {patient.name} на оффлайн-прием к {doctor.name} на {date}")
        return Appointment(appointment_id=1, patient=patient, doctor=doctor, date=date)

    def confirm_appointment(self, appointment: Appointment):
        print(f"[Offline] Подтверждение оффлайн-приема {appointment.appointment_id} для {appointment.patient.name}")
