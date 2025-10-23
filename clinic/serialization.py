"""Сериализация/десериализация пациентов и приёмов в единый JSON."""
import json
from typing import List, Dict, Any
from clinic.patients import Patient, AdultPatient, ChildPatient, SeniorPatient
from clinic.appointments import Appointment, Service
from clinic.doctors import Doctor
from clinic.utils import IDManager

def patient_to_dict(patient: Patient) -> dict:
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
        "patient_id": appointment.patient.patient_id,
        "doctor": {"doctor_id": appointment.doctor.doctor_id, "name": appointment.doctor.name, "specialty": appointment.doctor.specialty} if appointment.doctor else None,
        "date": appointment.date,
        "diagnosis": appointment.diagnosis,
        "prescription": appointment.prescription,
        "services": [service_to_dict(s) for s in appointment.services],
    }


def appointment_from_dict(data: dict, patients_by_id: Dict[int, Patient]) -> Appointment:
    patient = patients_by_id.get(data["patient_id"])
    if patient is None:
        raise ValueError(f"Пациент с ID {data['patient_id']} не найден при десериализации приёма")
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


def save_all(filename: str, patients: List[Patient], appointments: List[Appointment], id_manager: IDManager):
    """Сохраняет patients и appointments и состояние id_manager в единый JSON."""
    payload = {
        "patients": [patient_to_dict(p) for p in patients],
        "appointments": [appointment_to_dict(a) for a in appointments],
        "ids": id_manager.to_dict()
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=4)


def load_all(filename: str) -> (List[Patient], List[Appointment], IDManager):
    """Загружает данные из единого JSON-файла. Возвращает (patients, appointments, id_manager)."""
    with open(filename, "r", encoding="utf-8") as f:
        payload = json.load(f)

    patients_raw = payload.get("patients", [])
    patients = [patient_from_dict(p) for p in patients_raw]
    patients_by_id = {p.patient_id: p for p in patients}

    appointments_raw = payload.get("appointments", [])
    appointments = [appointment_from_dict(a, patients_by_id) for a in appointments_raw]

    ids = payload.get("ids", {})
    id_manager = IDManager.from_dict(ids)
    return patients, appointments, id_manager
