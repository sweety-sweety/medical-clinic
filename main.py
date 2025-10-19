from clinic.patients import AdultPatient, ChildPatient, SeniorPatient
from clinic.doctors import Doctor
from clinic.appointments import Appointment, Service
from clinic.mixins import LoggingMixin, NotificationMixin
from clinic.chain_of_responsibility import DoctorHandler, DepartmentHeadHandler, ChiefPhysicianHandler, \
    DiagnosisChangeRequest
from clinic.template_method import OnlineAppointmentProcess, OfflineAppointmentProcess
from clinic.serialization import save_to_file, load_from_file
from clinic.interfaces import Schedulable, Reportable
from clinic.factories import PatientFactory
from clinic.decorators import check_permissions
from clinic.exceptions import InvalidPatientError, PermissionDeniedError, AppointmentNotFoundError
from clinic.utils import logger


class ClinicScheduler(Schedulable, Reportable, LoggingMixin, NotificationMixin):
    """
    Класс клиники, реализующий запись на прием, генерацию отчетов,
    логирование и отправку уведомлений.
    """

    def __init__(self):
        self.patients = []
        self.appointments = []
        self.role = "admin"  # для демонстрации декоратора прав доступа

    # --- Пациенты ---
    def add_patient(self, patient):
        if not patient.name or patient.age <= 0:
            raise InvalidPatientError("Некорректные данные пациента")
        self.patients.append(patient)
        self.log_action(f"Добавлен пациент: {patient.name}")
        self.send_notification(f"Пациент {patient.name} добавлен в систему")

    def remove_patient(self, patient_id):
        self.patients = [p for p in self.patients if p.patient_id != patient_id]
        self.log_action(f"Удален пациент с ID: {patient_id}")

    def get_all_patients(self):
        return self.patients

    def search_by_name(self, name):
        return [p for p in self.patients if name.lower() in p.name.lower()]

    # --- Приемы ---
    @check_permissions("admin")
    def schedule_appointment(self, patient, date, doctor=None, process_type="online"):
        if process_type == "online":
            process = OnlineAppointmentProcess()
        else:
            process = OfflineAppointmentProcess()

        appointment = process.schedule_appointment(patient, doctor, date)
        appointment.appointment_id = len(self.appointments) + 1
        self.appointments.append(appointment)

        self.log_action(
            f"Создан прием {appointment.appointment_id} для {patient.name} к врачу {doctor.name if doctor else 'Не назначен'} на {date}")
        self.send_notification(f"Ваш прием на {date} подтвержден")
        return appointment

    def get_appointment(self, appointment_id):
        for app in self.appointments:
            if app.appointment_id == appointment_id:
                return app
        raise AppointmentNotFoundError(f"Прием с ID {appointment_id} не найден")

    # --- Генерация отчетов ---
    def generate_report(self, **kwargs):
        report_type = kwargs.get('type', 'appointments')

        if report_type == 'patients':
            return self._generate_patients_report()
        else:
            return self._generate_appointments_report()

    def _generate_patients_report(self):
        report_lines = ["=== ОТЧЕТ ПО ПАЦИЕНТАМ ==="]
        for patient in sorted(self.patients, key=lambda x: x.age):
            report_lines.append(f"{patient} - История: {patient.medical_history}")
        report = "\n".join(report_lines)
        self.log_action("Сгенерирован отчет по пациентам")
        return report

    def _generate_appointments_report(self):
        report_lines = ["=== ОТЧЕТ ПО ПРИЕМАМ ==="]
        for app in self.appointments:
            services_str = ", ".join(s.name for s in app.services) if app.services else "Нет услуг"
            total_cost = app.calculate_total()
            report_lines.append(
                f"Прием {app.appointment_id}: {app.patient.name} у {app.doctor.name if app.doctor else 'Не назначен'} "
                f"на {app.date}. Услуги: {services_str}. Стоимость: {total_cost} ₽"
            )
        report = "\n".join(report_lines)
        self.log_action("Сгенерирован отчет по приемам")
        return report


def demonstrate_all_features():
    """Демонстрация всех возможностей системы"""

    print("=== ДЕМОНСТРАЦИЯ СИСТЕМЫ МЕДИЦИНСКОЙ КЛИНИКИ ===\n")

    # Создаем клинику
    clinic = ClinicScheduler()

    # 1. Демонстрация фабрики пациентов
    print("1. СОЗДАНИЕ ПАЦИЕНТОВ ЧЕРЕЗ ФАБРИКУ:")
    try:
        adult = PatientFactory.create_patient(
            "adult", 1, "Иван Иванов", 35, "М",
            {"occupation": "Инженер"}, ["ОРВИ 2022", "Гастрит 2023"]
        )
        child = PatientFactory.create_patient(
            "child", 2, "Маша Петрова", 10, "Ж",
            {"guardian": "Ольга Петрова"}, ["Аллергия на пыль"]
        )
        senior = PatientFactory.create_patient(
            "senior", 3, "Сергей Сидоров", 70, "М",
            {"chronic_conditions": ["Диабет", "Гипертония"]}, ["Грипп 2020"]
        )

        clinic.add_patient(adult)
        clinic.add_patient(child)
        clinic.add_patient(senior)

        for patient in clinic.patients:
            print(f"  - {patient}")
            print(f"    История: {patient.get_medical_history()}")
    except InvalidPatientError as e:
        print(f"  Ошибка: {e}")

    print("\n2. ДЕМОНСТРАЦИЯ МЕТОДОВ СРАВНЕНИЯ:")
    print(f"  {adult.name} ({adult.age} лет) > {child.name} ({child.age} лет): {adult > child}")
    print(f"  {child.name} ({child.age} лет) < {senior.name} ({senior.age} лет): {child < senior}")

    # 2. Создаем врачей
    print("\n3. СОЗДАНИЕ ВРАЧЕЙ:")
    doctor1 = Doctor(1, "Иван Смирнов", "Терапевт")
    doctor2 = Doctor(2, "Ольга Кузнецова", "Педиатр")
    print(f"  - {doctor1}")
    print(f"  - {doctor2}")

    # 3. Демонстрация записи на прием (шаблонный метод)
    print("\n4. ЗАПИСЬ НА ПРИЕМ (ШАБЛОННЫЙ МЕТОД):")
    try:
        appointment1 = clinic.schedule_appointment(adult, "2025-10-20", doctor1, "online")
        appointment2 = clinic.schedule_appointment(child, "2025-10-21", doctor2, "offline")

        # Добавляем услуги
        appointment1.add_service(Service("Консультация терапевта", 1500))
        appointment1.add_service(Service("Анализ крови", 500))
        appointment2.add_service(Service("Консультация педиатра", 1200))
        appointment2.add_service(Service("Вакцинация", 800))

        print(f"  Общая стоимость приема 1: {appointment1.calculate_total()} ₽")
        print(f"  Общая стоимость приема 2: {appointment2.calculate_total()} ₽")

    except Exception as e:
        print(f"  Ошибка при записи: {e}")

    # 4. Демонстрация цепочки обязанностей
    print("\n5. ЦЕПОЧКА ОБЯЗАННОСТЕЙ (ИЗМЕНЕНИЕ ДИАГНОЗА):")
    chief = ChiefPhysicianHandler()
    dept_head = DepartmentHeadHandler(next_handler=chief)
    doctor_handler = DoctorHandler(next_handler=dept_head)

    requests = [
        DiagnosisChangeRequest("Иван Иванов", "ОРВИ", "Легкая простуда", "minor"),
        DiagnosisChangeRequest("Сергей Сидоров", "Грипп", "Тяжелая пневмония", "major"),
        DiagnosisChangeRequest("Маша Петрова", "Аллергия", "Бронхиальная астма", "medium")
    ]

    for request in requests:
        result = doctor_handler.handle(request)
        print(f"  {result}")

    # 5. Демонстрация поиска пациентов
    print("\n6. ПОИСК ПАЦИЕНТОВ:")
    found_patients = clinic.search_by_name("Иван")
    for patient in found_patients:
        print(f"  Найден: {patient}")

    # 6. Демонстрация отчетов
    print("\n7. ГЕНЕРАЦИЯ ОТЧЕТОВ:")
    print(clinic.generate_report(type='patients'))
    print("\n" + clinic.generate_report(type='appointments'))

    # 7. Демонстрация сериализации
    print("\n8. СЕРИАЛИЗАЦИЯ ДАННЫХ:")
    try:
        save_to_file(clinic.patients, "data/patients.json", "patients")
        save_to_file(clinic.appointments, "data/appointments.json", "appointments")
        print("  Данные сохранены в файлы")

        # Загрузка данных
        loaded_patients = load_from_file("data/patients.json", "patients")
        loaded_appointments = load_from_file("data/appointments.json", "appointments")
        print(f"  Загружено пациентов: {len(loaded_patients)}")
        print(f"  Загружено приемов: {len(loaded_appointments)}")

    except Exception as e:
        print(f"  Ошибка при сериализации: {e}")

    # 8. Демонстрация исключений
    print("\n9. ОБРАБОТКА ИСКЛЮЧЕНИЙ:")
    try:
        # Попытка создать пациента с некорректными данными
        invalid_patient = PatientFactory.create_patient("adult", 4, "", -5, "М", {})
        clinic.add_patient(invalid_patient)
    except InvalidPatientError as e:
        print(f"  Перехвачено исключение: {e}")

    try:
        # Попытка найти несуществующий прием
        clinic.get_appointment(999)
    except AppointmentNotFoundError as e:
        print(f"  Перехвачено исключение: {e}")

    print("\n=== ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА ===")


if __name__ == "__main__":
    demonstrate_all_features()