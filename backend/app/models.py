from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base

class Patient(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    uhid = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    department = Column(String(255), nullable=False)
    doctor = Column(String(255), nullable=False)
    phone = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True, index=True)
    token_no = Column(String(255), nullable=False)
    patient_name = Column(String(255), nullable=False)
    doctor_name = Column(String(255), nullable=False)
    visit_date = Column(String(255), nullable=False)
    fee = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class BedAllocation(Base):
    __tablename__ = "beds"
    id = Column(Integer, primary_key=True, index=True)
    bed_code = Column(String(255), nullable=False)
    ward = Column(String(255), nullable=False)
    patient_name = Column(String(255), nullable=False)
    daily_rate = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Invoice(Base):
    __tablename__ = "billing"
    id = Column(Integer, primary_key=True, index=True)
    invoice_no = Column(String(255), nullable=False)
    patient_name = Column(String(255), nullable=False)
    payer = Column(String(255), nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

