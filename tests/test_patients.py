import pytest
from clinic.patients import AdultPatient, ChildPatient, SeniorPatient
from clinic.exceptions import InvalidPatientError

def test_adult_patient_str_and_history():
    p = AdultPatient(1, "Иван", 30, "М", "Инженер", ["ОРВИ"])
    assert "Иван" in str(p)
    assert "Инженер" in p.get_medical_history()

def test_negative_age_raises():
    with pytest.raises(InvalidPatientError):
        AdultPatient(2, "Ошибка", -1, "М", "None")
