from sqlalchemy.orm import Session
from app import models

def seed_initial_data(db: Session):
    if db.query(models.Patient).count() == 0:
        for row in [{'uhid': 'UHID-2026-101', 'full_name': 'Rajeshwar Sharma', 'department': 'Cardiology', 'doctor': 'Dr. Ananya Mehta', 'phone': '+91 98201 11234', 'status': 'Admitted'}, {'uhid': 'UHID-2026-102', 'full_name': 'Priya Deshmukh', 'department': 'Orthopedics', 'doctor': 'Dr. Vikram Joshi', 'phone': '+91 98112 55410', 'status': 'Active'}, {'uhid': 'UHID-2026-103', 'full_name': 'Aarav Kulkarni', 'department': 'Pediatrics', 'doctor': 'Dr. Neha Kapoor', 'phone': '+91 99204 88122', 'status': 'Completed'}, {'uhid': 'UHID-2026-104', 'full_name': 'Suresh Nair', 'department': 'Neurology', 'doctor': 'Dr. R. Subramanian', 'phone': '+91 97654 22109', 'status': 'Critical'}]:
            db.add(models.Patient(**row))
    if db.query(models.Appointment).count() == 0:
        for row in [{'token_no': 'OPD-014', 'patient_name': 'Meera Iyer', 'doctor_name': 'Dr. Ananya Mehta', 'visit_date': '2026-12-17', 'fee': 800, 'status': 'In Progress'}, {'token_no': 'OPD-015', 'patient_name': 'Karan Malhotra', 'doctor_name': 'Dr. Vikram Joshi', 'visit_date': '2026-12-17', 'fee': 600, 'status': 'Scheduled'}, {'token_no': 'OPD-016', 'patient_name': 'Sunita Verma', 'doctor_name': 'Dr. Neha Kapoor', 'visit_date': '2026-12-17', 'fee': 500, 'status': 'Completed'}]:
            db.add(models.Appointment(**row))
    if db.query(models.BedAllocation).count() == 0:
        for row in [{'bed_code': 'ICU-04', 'ward': 'ICU', 'patient_name': 'Suresh Nair', 'daily_rate': 12500, 'status': 'Occupied'}, {'bed_code': 'DLX-208', 'ward': 'Private Deluxe', 'patient_name': 'Rajeshwar Sharma', 'daily_rate': 6500, 'status': 'Occupied'}, {'bed_code': 'SEM-112', 'ward': 'Semi-Private', 'patient_name': 'Available', 'daily_rate': 3500, 'status': 'Active'}]:
            db.add(models.BedAllocation(**row))
    if db.query(models.Invoice).count() == 0:
        for row in [{'invoice_no': 'INV-HMS-901', 'patient_name': 'Rajeshwar Sharma', 'payer': 'Star Health TPA', 'amount': 145000, 'status': 'Approved'}, {'invoice_no': 'INV-HMS-902', 'patient_name': 'Priya Deshmukh', 'payer': 'Self Pay', 'amount': 28400, 'status': 'Paid'}, {'invoice_no': 'INV-HMS-903', 'patient_name': 'Suresh Nair', 'payer': 'HDFC Ergo TPA', 'amount': 210000, 'status': 'Pending'}]:
            db.add(models.Invoice(**row))
    db.commit()
