# main.py

from clinic.patients import AdultPatient, ChildPatient, SeniorPatient
from clinic.doctors import Doctor
from clinic.appointments import Service
from clinic.mixins import LoggingMixin, NotificationMixin
from clinic.chain_of_responsibility import DoctorHandler, DepartmentHeadHandler, ChiefPhysicianHandler, DiagnosisChangeRequest
from clinic.template_method import OnlineAppointmentProcess, OfflineAppointmentProcess
from clinic.serialization import save_to_file, load_from_file
from clinic.interfaces import Schedulable, Reportable
from clinic.logger import logger


class ClinicScheduler(Schedulable, Reportable, LoggingMixin, NotificationMixin):
    """
    Класс клиники, реализующий запись на прием, генерацию отчетов,
    логирование и отправку уведомлений.
    """

    def __init__(self):
        self.patients = []
        self.appointments = []

    # --- Пациенты ---
    def add_patient(self, patient):
        self.patients.append(patient)
        self.log_action(f"Добавлен пациент: {patient.name}")
        self.send_notification(f"Пациент {patient.name} добавлен в систему")

    # --- Приемы ---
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


if __name__ == "__main__":
    # --- Создаем пациентов ---
    adult = AdultPatient(1, "Иван Иванов", 35, "М", "Инженер", ["ОРВИ 2022"])
    child = ChildPatient(2, "Маша Петрова", 10, "Ж", "Ольга Петрова", ["Аллергия на пыль"])
    senior = SeniorPatient(3, "Сергей Сидоров", 70, "М", ["Диабет"], ["Грипп 2020"])

    # --- Создаем врачей ---
    doctor1 = Doctor(1, "Иван Смирнов", "Терапевт")
    doctor2 = Doctor(2, "Ольга Кузнецова", "Педиатр")

    # --- Создаем клинику ---
    clinic = ClinicScheduler()
    clinic.add_patient(adult)
    clinic.add_patient(child)
    clinic.add_patient(senior)

    # --- Записываем на прием ---
    appointment1 = clinic.schedule_appointment(adult, "2025-10-20", doctor1)
    appointment2 = clinic.schedule_appointment(child, "2025-10-21", doctor2)

    # --- Добавляем услуги ---
    appointment1.add_service(Service("Консультация терапевта", 1500))
    appointment1.add_service(Service("Анализ крови", 500))
    appointment2.add_service(Service("Консультация педиатра", 1200))

    # --- Демонстрация цепочки обязанностей ---
    chief = ChiefPhysicianHandler()
    dept_head = DepartmentHeadHandler(next_handler=chief)
    doctor_handler = DoctorHandler(next_handler=dept_head)

    request = DiagnosisChangeRequest("Иван Иванов", "ОРВИ", "Легкая простуда", "minor")
    print(doctor_handler.handle(request))

    request2 = DiagnosisChangeRequest("Сергей Сидоров", "Грипп", "Тяжелая пневмония", "major")
    print(doctor_handler.handle(request2))

    # --- Генерация отчета ---
    print("\n--- Отчет по приемам ---")
    print(clinic.generate_report())

    # --- Сохранение данных в JSON ---
    save_to_file(clinic.patients, "patients.json", "patients")
    save_to_file(clinic.appointments, "appointments.json", "appointments")

    # --- Загрузка данных из JSON ---
    loaded_patients = load_from_file("patients.json", "patients")
    loaded_appointments = load_from_file("appointments.json", "appointments")

    print("\n--- Загруженные данные ---")
    for p in loaded_patients:
        print(p)
    for a in loaded_appointments:
        print(a)
