from clinic.utils import IDManager
from main import ClinicScheduler
from clinic.factories import PatientFactory
from clinic.doctors import Doctor
from clinic.appointments import Service
from clinic.serialization import save_all, load_all

def test_integration_save_load(tmp_path):
    idm = IDManager()
    clinic = ClinicScheduler(id_manager=idm)
    p = PatientFactory.create_patient("adult", idm.get_next_patient_id(), "Test", 25, "М", {"occupation":"X"})
    clinic.add_patient(p)
    d = Doctor(1, "Doc", "Spec")
    ap = clinic.schedule_appointment(p, "2025-11-11", d)
    ap.add_service(Service("TestSvc", 100))
    file = tmp_path / "all.json"
    save_all(str(file), clinic.patients, clinic.appointments, idm)
    p2, a2, idm2 = load_all(str(file))
    assert len(p2) == 1
    assert len(a2) == 1
    assert a2[0].calculate_total() == 100
