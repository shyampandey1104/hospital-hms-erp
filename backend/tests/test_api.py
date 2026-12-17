from fastapi.testclient import TestClient
from app.main import app


def test_health_and_dashboard():
    with TestClient(app) as client:
        res = client.get("/health")
        assert res.status_code == 200
        assert res.json()["status"] == "ok"

        dash = client.get("/api/dashboard")
        assert dash.status_code == 200
        assert "patients" in dash.json()["counts"]


def test_crud_patients():
    with TestClient(app) as client:
        payload = {'uhid': 'UHID-2026-101', 'full_name': 'Rajeshwar Sharma', 'department': 'Cardiology', 'doctor': 'Dr. Ananya Mehta', 'phone': '+91 98201 11234', 'status': 'Admitted'}
        created = client.post("/api/patients", json=payload)
        assert created.status_code == 201
        item_id = created.json()["id"]

        listed = client.get("/api/patients")
        assert listed.status_code == 200
        assert any(r["id"] == item_id for r in listed.json())

        deleted = client.delete(f"/api/patients/{item_id}")
        assert deleted.status_code == 204
