from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from ..db.base import get_db
from ..models.user import User
from ..schemas.schemas import PasswordCreate, PasswordResponse
from ..services.encryption import encrypt_password, decrypt_password
from ..services.strength import assess_password_strength

router = APIRouter()

@router.post("/passwords/", response_model=PasswordResponse)
def create_password(password: PasswordCreate, db: Session = Depends(get_db)):
    password_strength = assess_password_strength(password.value)
    if not password_strength['strong']:
        raise HTTPException(status_code=400, detail="Password is not strong enough")
    
    encrypted_password = encrypt_password(password.value)
    db_password = User(password=encrypted_password)
    db.add(db_password)
    db.commit()
    db.refresh(db_password)
    return db_password

@router.get("/passwords/{password_id}", response_model=PasswordResponse)
def read_password(password_id: int, db: Session = Depends(get_db)):
    db_password = db.query(User).filter(User.id == password_id).first()
    if db_password is None:
        raise HTTPException(status_code=404, detail="Password not found")
    return db_password

@router.put("/passwords/{password_id}", response_model=PasswordResponse)
def update_password(password_id: int, password: PasswordCreate, db: Session = Depends(get_db)):
    db_password = db.query(User).filter(User.id == password_id).first()
    if db_password is None:
        raise HTTPException(status_code=404, detail="Password not found")
    
    password_strength = assess_password_strength(password.value)
    if not password_strength['strong']:
        raise HTTPException(status_code=400, detail="Password is not strong enough")
    
    db_password.password = encrypt_password(password.value)
    db.commit()
    db.refresh(db_password)
    return db_password

@router.delete("/passwords/{password_id}")
def delete_password(password_id: int, db: Session = Depends(get_db)):
    db_password = db.query(User).filter(User.id == password_id).first()
    if db_password is None:
        raise HTTPException(status_code=404, detail="Password not found")
    
    db.delete(db_password)
    db.commit()
    return {"detail": "Password deleted successfully"}