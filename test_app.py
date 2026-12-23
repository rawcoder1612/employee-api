from app import get_employee

def test_get_employee():
  employee = get_employee()
  assert employee["id"] == 1
  assert employee["name"] == "sara"
  assert employee["role"] == "Developer"
