import os
import tempfile
from clinic.patients import AdultPatient
from clinic.doctors import Doctor
from clinic.appointments import Service
from clinic.serialization import save_all, load_all
from clinic.utils import IDManager

def test_save_load_roundtrip(tmp_path):
    p = AdultPatient(1, "Иван", 30, "М", "Инженер", ["h"])
    d = Doctor(1, "Док", "Спец")
    from clinic.appointments import Appointment
    a = Appointment(1, p, d, "2025-01-01")
    a.add_service(Service("X", 100))
    idm = IDManager(next_patient_id=2, next_appointment_id=2)
    file = tmp_path / "data.json"
    save_all(str(file), [p], [a], idm)
    patients, appointments, loaded_idm = load_all(str(file))
    assert len(patients) == 1
    assert len(appointments) == 1
    assert loaded_idm.next_patient_id == 2
    assert loaded_idm.next_appointment_id == 2
