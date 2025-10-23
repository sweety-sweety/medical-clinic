"""Сериализация/десериализация пациентов и приёмов в JSON."""

import json
from typing import List
from clinic.patients import Patient, AdultPatient, ChildPatient, SeniorPatient
from clinic.appointments import Appointment, Service
from clinic.doctors import Doctor


def patient_to_dict(patient: Patient) -> dict:
    """Преобразует Patient -> dict."""
    data = {
        "type": type(patient).__name__,
        "patient_id": patient.patient_id,
        "name": patient.name,
        "age": patient.age,
        "gender": patient.gender,
        "medical_history": patient.medical_history,
    }
    if isinstance(patient, AdultPatient):
        data["occupation"] = patient.occupation
    elif isinstance(patient, ChildPatient):
        data["guardian"] = patient.guardian
    elif isinstance(patient, SeniorPatient):
        data["chronic_conditions"] = patient.chronic_conditions
    return data


def patient_from_dict(data: dict) -> Patient:
    """Создаёт Patient из dict."""
    t = data.get("type", "").lower()
    if t == "adultpatient":
        return AdultPatient(data["patient_id"], data["name"], data["age"], data["gender"], data.get("occupation", ""), data.get("medical_history"))
    if t == "childpatient":
        return ChildPatient(data["patient_id"], data["name"], data["age"], data["gender"], data.get("guardian", ""), data.get("medical_history"))
    if t == "seniorpatient":
        return SeniorPatient(data["patient_id"], data["name"], data["age"], data["gender"], data.get("chronic_conditions", []), data.get("medical_history"))
    raise ValueError(f"Неизвестный тип пациента: {data.get('type')}")


def service_to_dict(service: Service) -> dict:
    return {"name": service.name, "price": service.price}


def service_from_dict(data: dict) -> Service:
    return Service(name=data["name"], price=data["price"])


def appointment_to_dict(appointment: Appointment) -> dict:
    return {
        "appointment_id": appointment.appointment_id,
        "patient": patient_to_dict(appointment.patient),
        "doctor": {"doctor_id": appointment.doctor.doctor_id, "name": appointment.doctor.name, "specialty": appointment.doctor.specialty} if appointment.doctor else None,
        "date": appointment.date,
        "diagnosis": appointment.diagnosis,
        "prescription": appointment.prescription,
        "services": [service_to_dict(s) for s in appointment.services],
    }


def appointment_from_dict(data: dict) -> Appointment:
    patient = patient_from_dict(data["patient"])
    doc = data.get("doctor")
    doctor = Doctor(doc["doctor_id"], doc["name"], doc["specialty"]) if doc else None
    appointment = Appointment(
        appointment_id=data["appointment_id"],
        patient=patient,
        doctor=doctor,
        date=data["date"],
        diagnosis=data.get("diagnosis", ""),
        prescription=data.get("prescription", "")
    )
    for s in data.get("services", []):
        appointment.add_service(service_from_dict(s))
    return appointment


def save_to_file(obj_list: List, filename: str, obj_type: str):
    """
    Сохраняет список пациентов или приёмов в JSON файл.
    obj_type: 'patients' или 'appointments'
    """
    data = []
    if obj_type == "patients":
        data = [patient_to_dict(p) for p in obj_list]
    elif obj_type == "appointments":
        data = [appointment_to_dict(a) for a in obj_list]
    else:
        raise ValueError("obj_type должен быть 'patients' или 'appointments'")
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_from_file(filename: str, obj_type: str) -> List:
    """Загружает список объектов из JSON файла."""
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    if obj_type == "patients":
        return [patient_from_dict(d) for d in data]
    if obj_type == "appointments":
        return [appointment_from_dict(d) for d in data]
    raise ValueError("obj_type должен быть 'patients' или 'appointments'")
