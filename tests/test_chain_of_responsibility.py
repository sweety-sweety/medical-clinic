from clinic.chain_of_responsibility import DoctorHandler, DepartmentHeadHandler, ChiefPhysicianHandler, DiagnosisChangeRequest

def test_chain():
    chief = ChiefPhysicianHandler()
    head = DepartmentHeadHandler(next_handler=chief)
    doc = DoctorHandler(next_handler=head)

    r1 = DiagnosisChangeRequest("A", "old", "new", "minor")
    assert "Doctor approved" in doc.handle(r1)

    r2 = DiagnosisChangeRequest("B", "old", "new", "medium")
    assert "Department Head approved" in doc.handle(r2)

    r3 = DiagnosisChangeRequest("C", "old", "new", "major")
    assert "Chief Physician" in doc.handle(r3)
