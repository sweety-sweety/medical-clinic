"""CLI для медицинской клиники — argparse."""
import argparse
from clinic.utils import IDManager
from clinic.factories import PatientFactory
from clinic.doctors import Doctor
from clinic.appointments import Service
from main import ClinicScheduler
from clinic.serialization import save_all, load_all
import sys

DATA_FILE = "data/clinic_data.json"

def main(argv=None):
    parser = argparse.ArgumentParser(description="CLI для medical_clinic")
    sub = parser.add_subparsers(dest="cmd")

    # add-patient
    add_p = sub.add_parser("add-patient", help="Добавить пациента")
    add_p.add_argument("--type", required=True, choices=["adult", "child", "senior"])
    add_p.add_argument("--name", required=True)
    add_p.add_argument("--age", required=True, type=int)
    add_p.add_argument("--gender", required=True)
    add_p.add_argument("--extra", nargs="*", help="Доп. поля, например occupation=Инженер", default=[])

    # list-patients
    sub.add_parser("list-patients", help="Показать всех пациентов")

    # schedule
    sch = sub.add_parser("schedule", help="Записать на прием")
    sch.add_argument("--patient-id", required=True, type=int)
    sch.add_argument("--doctor-name", required=True)
    sch.add_argument("--doctor-specialty", required=True)
    sch.add_argument("--date", required=True)

    # add-service
    svc = sub.add_parser("add-service", help="Добавить услугу к приему")
    svc.add_argument("--appointment-id", required=True, type=int)
    svc.add_argument("--name", required=True)
    svc.add_argument("--price", required=True, type=float)

    # list-appointments
    sub.add_parser("list-appointments", help="Показать все приёмы")

    # save/load
    sub.add_parser("save", help="Сохранить данные")
    sub.add_parser("load", help="Загрузить данные")

    args = parser.parse_args(argv)

    # Попытка загрузить существующие данные
    try:
        patients, appointments, id_manager = load_all(DATA_FILE)
    except Exception:
        id_manager = IDManager()
        patients, appointments = [], []

    clinic = ClinicScheduler(id_manager=id_manager, role="admin")
    clinic.patients = patients
    clinic.appointments = appointments

    if args.cmd == "add-patient":
        extra = {}
        for item in args.extra:
            if "=" in item:
                k, v = item.split("=", 1)
                extra[k] = v
        pid = id_manager.get_next_patient_id()
        patient = PatientFactory.create_patient(args.type, pid, args.name, args.age, args.gender, extra_info=extra)
        clinic.add_patient(patient)
        print(f"Пациент добавлен с ID={patient.patient_id}")

    elif args.cmd == "list-patients":
        for p in clinic.get_all_patients():
            print(p)

    elif args.cmd == "schedule":
        patient = next((p for p in clinic.patients if p.patient_id == args.patient_id), None)
        if not patient:
            print("Пациент не найден")
            sys.exit(1)
        doctor = Doctor(0, args.doctor_name, args.doctor_specialty)
        ap = clinic.schedule_appointment(patient, args.date, doctor)
        print(f"Прием создан ID={ap.appointment_id}")

    elif args.cmd == "add-service":
        ap = next((a for a in clinic.appointments if a.appointment_id == args.appointment_id), None)
        if not ap:
            print("Прием не найден")
            sys.exit(1)
        svc_obj = Service(args.name, args.price)
        ap.add_service(svc_obj)
        print("Услуга добавлена")

    elif args.cmd == "list-appointments":
        for a in clinic.appointments:
            print(a)

    elif args.cmd == "save":
        save_all(DATA_FILE, clinic.patients, clinic.appointments, id_manager)
        print("Сохранено")

    elif args.cmd == "load":
        try:
            patients, appointments, id_manager = load_all(DATA_FILE)
            print("Загружено")
        except Exception as e:
            print("Ошибка загрузки:", e)
            sys.exit(1)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
