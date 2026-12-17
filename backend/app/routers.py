from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix='/api', tags=['ERP Modules'])

@router.get('/patients', response_model=List[schemas.PatientOut])
def list_patients(db: Session = Depends(get_db)):
    return db.query(models.Patient).order_by(models.Patient.id.desc()).all()

@router.post('/patients', response_model=schemas.PatientOut, status_code=201)
def create_patients(payload: schemas.PatientCreate, db: Session = Depends(get_db)):
    item = models.Patient(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/patients/{item_id}', status_code=204)
def delete_patients(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Patient).filter(models.Patient.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Patient not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/appointments', response_model=List[schemas.AppointmentOut])
def list_appointments(db: Session = Depends(get_db)):
    return db.query(models.Appointment).order_by(models.Appointment.id.desc()).all()

@router.post('/appointments', response_model=schemas.AppointmentOut, status_code=201)
def create_appointments(payload: schemas.AppointmentCreate, db: Session = Depends(get_db)):
    item = models.Appointment(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/appointments/{item_id}', status_code=204)
def delete_appointments(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Appointment).filter(models.Appointment.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Appointment not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/beds', response_model=List[schemas.BedAllocationOut])
def list_beds(db: Session = Depends(get_db)):
    return db.query(models.BedAllocation).order_by(models.BedAllocation.id.desc()).all()

@router.post('/beds', response_model=schemas.BedAllocationOut, status_code=201)
def create_beds(payload: schemas.BedAllocationCreate, db: Session = Depends(get_db)):
    item = models.BedAllocation(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/beds/{item_id}', status_code=204)
def delete_beds(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.BedAllocation).filter(models.BedAllocation.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Bed Allocation not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/billing', response_model=List[schemas.InvoiceOut])
def list_billing(db: Session = Depends(get_db)):
    return db.query(models.Invoice).order_by(models.Invoice.id.desc()).all()

@router.post('/billing', response_model=schemas.InvoiceOut, status_code=201)
def create_billing(payload: schemas.InvoiceCreate, db: Session = Depends(get_db)):
    item = models.Invoice(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/billing/{item_id}', status_code=204)
def delete_billing(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Invoice).filter(models.Invoice.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Invoice not found')
    db.delete(item)
    db.commit()
    return None

