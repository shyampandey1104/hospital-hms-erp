from typing import Optional
from pydantic import BaseModel, ConfigDict

class PatientBase(BaseModel):
    uhid: str
    full_name: str
    department: str
    doctor: str
    phone: str
    status: str

class PatientCreate(PatientBase):
    pass

class PatientOut(PatientBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class AppointmentBase(BaseModel):
    token_no: str
    patient_name: str
    doctor_name: str
    visit_date: str
    fee: float
    status: str

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentOut(AppointmentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BedAllocationBase(BaseModel):
    bed_code: str
    ward: str
    patient_name: str
    daily_rate: float
    status: str

class BedAllocationCreate(BedAllocationBase):
    pass

class BedAllocationOut(BedAllocationBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class InvoiceBase(BaseModel):
    invoice_no: str
    patient_name: str
    payer: str
    amount: float
    status: str

class InvoiceCreate(InvoiceBase):
    pass

class InvoiceOut(InvoiceBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

