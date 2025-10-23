import pytest
from clinic.appointments import Service, Appointment
from clinic.patients import AdultPatient
from clinic.doctors import Doctor
from clinic.exceptions import ServiceError

def test_service_price_positive():
    with pytest.raises(ServiceError):
        Service("Bad", 0)
    with pytest.raises(ServiceError):
        Service("Bad", -10)

def test_appointment_total():
    p = AdultPatient(1, "Иван", 30, "М", "Инженер")
    d = Doctor(1, "Док", "Тест")
    a = Appointment(1, p, d, "2025-01-01")
    a.add_service(Service("S1", 100))
    a.add_service(Service("S2", 200))
    assert a.calculate_total() == 300
