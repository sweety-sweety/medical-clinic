"""Демонстрация работы и интеграции всех модулей."""
from clinic.factories import PatientFactory
from clinic.doctors import Doctor
from clinic.appointments import Service
from clinic.mixins import LoggingMixin, NotificationMixin
from clinic.interfaces import Schedulable, Reportable
from clinic.template_method import OnlineAppointmentProcess
from clinic.serialization import save_all, load_all
from clinic.chain_of_responsibility import DoctorHandler, DepartmentHeadHandler, ChiefPhysicianHandler, DiagnosisChangeRequest
from clinic.decorators import check_permissions
from clinic.exceptions import AppointmentNotFoundError
from clinic.utils import logger, IDManager

class ClinicScheduler(Schedulable, Reportable, LoggingMixin, NotificationMixin):
    def __init__(self, id_manager: IDManager, role: str = "admin"):
        self.patients = []
        self.appointments = []
        self.role = role
        self.id_manager = id_manager

    # Пациенты
    def add_patient(self, patient):
        self.patients.append(patient)
        self.log_action(f"Добавлен пациент: {patient.name}")
        self.send_notification(f"Пациент {patient.name} добавлен в систему")

    def remove_patient(self, patient_id: int):
        self.patients = [p for p in self.patients if p.patient_id != patient_id]
        self.log_action(f"Удален пациент с ID={patient_id}")

    def get_all_patients(self):
        return list(self.patients)

    def search_by_name(self, name: str):
        return [p for p in self.patients if name.lower() in p.name.lower()]

    # Приёмы
    def schedule_appointment(self, patient, date: str, doctor: Doctor = None):
        ap = OnlineAppointmentProcess().book_appointment(patient, doctor, date)
        ap_id = self.id_manager.get_next_appointment_id()
        ap._appointment_id = ap_id
        self.appointments.append(ap)
        self.log_action(f"Создан прием {ap.appointment_id} для {patient.name} к {doctor.name if doctor else 'Не назначен'} на {date}")
        self.send_notification(f"Ваш прием на {date} подтвержден")
        return ap

    def find_appointment(self, appointment_id: int):
        for a in self.appointments:
            if a.appointment_id == appointment_id:
                return a
        raise AppointmentNotFoundError(f"Прием с ID={appointment_id} не найден")

    @check_permissions("doctor")
    def change_diagnosis(self, appointment_id: int, new_diagnosis: str):
        ap = self.find_appointment(appointment_id)
        ap.diagnosis = new_diagnosis
        self.log_action(f"Диагноз у приёма {appointment_id} изменён на: {new_diagnosis}")
        self.send_notification(f"Диагноз приёма {appointment_id} обновлён")

    # Отчётность
    def generate_report(self, **kwargs) -> str:
        lines = []
        for a in self.appointments:
            services = ", ".join(s.name for s in a.services) if a.services else "Нет услуг"
            lines.append(f"[{a.appointment_id}] {a.patient.name} — {a.doctor.name if a.doctor else 'Не назначен'} — {a.date} — Услуги: {services}")
        report = "\n".join(lines)
        self.log_action("Сгенерирован отчет по приёмам")
        return report


def demo():
    id_manager = IDManager()
    # Фабрично создаём пациентов
    p1 = PatientFactory.create_patient("adult", id_manager.get_next_patient_id(), "Иван Иванов", 35, "М", {"occupation": "Инженер"}, ["ОРВИ 2022"])
    p2 = PatientFactory.create_patient("child", id_manager.get_next_patient_id(), "Маша Петрова", 10, "Ж", {"guardian": "Ольга Петрова"}, ["Аллергия"])
    p3 = PatientFactory.create_patient("senior", id_manager.get_next_patient_id(), "Сергей Сидоров", 70, "М", {"chronic_conditions": ["Диабет"]}, ["Грипп 2020"])

    d1 = Doctor(1, "Иван Смирнов", "Терапевт")
    d2 = Doctor(2, "Ольга Кузнецова", "Педиатр")

    clinic = ClinicScheduler(id_manager, role="admin")
    clinic.add_patient(p1); clinic.add_patient(p2); clinic.add_patient(p3)

    ap1 = clinic.schedule_appointment(p1, "2025-10-20", d1)
    ap2 = clinic.schedule_appointment(p2, "2025-10-21", d2)

    ap1.add_service(Service("Консультация терапевта", 1500))
    ap1.add_service(Service("Анализ крови", 500))
    ap2.add_service(Service("Консультация педиатра", 1200))

    print("\n--- Отчет по приёмам ---")
    print(clinic.generate_report())

    # цепочка обязанностей
    chief = ChiefPhysicianHandler()
    head = DepartmentHeadHandler(next_handler=chief)
    doc_handler = DoctorHandler(next_handler=head)

    req1 = DiagnosisChangeRequest("Иван Иванов", "ОРВИ", "Легкая простуда", "minor")
    req2 = DiagnosisChangeRequest("Сергей Сидоров", "Грипп", "Тяжелая пневмония", "major")
    print("\nChain results:")
    print(doc_handler.handle(req1))
    print(doc_handler.handle(req2))

    # смена роли и изменение диагноза
    clinic.role = "doctor"
    clinic.change_diagnosis(ap1.appointment_id, "Новый диагноз от врача")
    print("\nПосле изменения диагноза:")
    print(clinic.find_appointment(ap1.appointment_id))

    # Сохранение в единый файл
    save_all("data/clinic_data.json", clinic.patients, clinic.appointments, clinic.id_manager)
    print("\nДанные сохранены в data/clinic_data.json")

    # Пример загрузки:
    loaded_patients, loaded_appointments, loaded_ids = load_all("data/clinic_data.json")
    print("\nЗагруженные пациенты:")
    for p in loaded_patients:
        print(p)
    print("\nЗагруженные приёмы:")
    for a in loaded_appointments:
        print(a)


if __name__ == "__main__":
    demo()
