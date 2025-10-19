from clinic.patients import AdultPatient, ChildPatient, SeniorPatient
from clinic.doctors import Doctor
from clinic.appointments import Service
from clinic.mixins import LoggingMixin, NotificationMixin
from clinic.chain_of_responsibility import DoctorHandler, DepartmentHeadHandler, ChiefPhysicianHandler, DiagnosisChangeRequest
from clinic.template_method import OnlineAppointmentProcess
from clinic.serialization import save_to_file, load_from_file
from clinic.interfaces import Schedulable, Reportable


class ClinicScheduler(Schedulable, Reportable, LoggingMixin, NotificationMixin):
    """
    Класс клиники, реализующий запись на прием, генерацию отчетов,
    логирование и уведомления.
    """

    def __init__(self):
        self.patients = []
        self.appointments = []

    # --- Работа с пациентами ---
    def add_patient(self, patient):
        self.patients.append(patient)
        self.log_action(f"Добавлен пациент: {patient.name}")
        self.send_notification(f"Пациент {patient.name} добавлен в систему")

    def remove_patient(self, patient_id):
        self.patients = [p for p in self.patients if p.patient_id != patient_id]
        self.log_action(f"Удален пациент с ID: {patient_id}")
        self.send_notification(f"Пациент с ID {patient_id} удален из системы")

    def get_all_patients(self):
        return self.patients

    def search_by_name(self, name: str):
        return [p for p in self.patients if name.lower() in p.name.lower()]

    # --- Работа с приемами ---
    def schedule_appointment(self, patient, date, doctor=None):
        appointment_id = len(self.appointments) + 1
        appointment = OnlineAppointmentProcess().schedule_appointment(patient, doctor, date)
        self.appointments.append(appointment)
        self.log_action(f"Создан прием {appointment.appointment_id} для {patient.name} к врачу {doctor.name if doctor else 'Не назначен'} на {date}")
        self.send_notification(f"Ваш прием на {date} подтвержден")
        return appointment

    # --- Генерация отчетов ---
    def generate_report(self, **kwargs):
        report_lines = []
        for app in self.appointments:
            services_str = ", ".join(s.name for s in app.services) if app.services else "Нет услуг"
            report_lines.append(f"Прием {app.appointment_id}: {app.patient.name} у {app.doctor.name if app.doctor else 'Не назначен'} на {app.date}. Услуги: {services_str}")
        report = "\n".join(report_lines)
        self.log_action("Сгенерирован отчет по приемам")
        return report
