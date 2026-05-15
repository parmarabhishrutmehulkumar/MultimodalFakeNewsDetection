from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import random
from ..models import schemas
from ...db import models
from ..utils.auth_utils import get_password_hash, verify_password, create_access_token, get_db

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

@router.post("/register", response_model=schemas.UserResponse)
async def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if user exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    hashed_password = get_password_hash(user.password)
    new_user = models.User(
        email=user.email,
        full_name=user.full_name,
        password_hash=hashed_password,
        is_verified=0
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Generate OTP
    otp_code = str(random.randint(100000, 999999))
    otp_record = models.OTPRecord(
        email=user.email,
        otp_code=otp_code,
        expires_at=datetime.utcnow() + timedelta(minutes=10)
    )
    db.add(otp_record)
    db.commit()
    
    print(f"DEBUG: OTP for {user.email} is {otp_code}") # Simulate sending email
    
    return {
        "email": new_user.email,
        "full_name": new_user.full_name,
        "is_verified": False
    }

@router.post("/verify-otp")
async def verify_otp(data: schemas.OTPVerify, db: Session = Depends(get_db)):
    otp_record = db.query(models.OTPRecord).filter(
        models.OTPRecord.email == data.email,
        models.OTPRecord.otp_code == data.otp_code
    ).order_by(models.OTPRecord.created_at.desc()).first()
    
    if not otp_record or otp_record.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    
    user = db.query(models.User).filter(models.User.email == data.email).first()
    if user:
        user.is_verified = 1
        db.commit()
    
    # Clean up OTP
    db.delete(otp_record)
    db.commit()
    
    return {"message": "Email verified successfully"}

@router.post("/login", response_model=schemas.Token)
async def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data.email).first()
    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    if not user.is_verified:
        raise HTTPException(status_code=400, detail="Please verify your email first")
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/forgot-password")
async def forgot_password(email: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        # Don't reveal if user exists
        return {"message": "If this email is registered, you will receive an OTP"}
    
    otp_code = str(random.randint(100000, 999999))
    otp_record = models.OTPRecord(
        email=email,
        otp_code=otp_code,
        expires_at=datetime.utcnow() + timedelta(minutes=10)
    )
    db.add(otp_record)
    db.commit()
    
    print(f"DEBUG: Password reset OTP for {email} is {otp_code}")
    return {"message": "OTP sent successfully"}

@router.post("/reset-password")
async def reset_password(data: schemas.PasswordReset, db: Session = Depends(get_db)):
    otp_record = db.query(models.OTPRecord).filter(
        models.OTPRecord.email == data.email,
        models.OTPRecord.otp_code == data.otp_code
    ).order_by(models.OTPRecord.created_at.desc()).first()
    
    if not otp_record or otp_record.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Invalid or expired OTP")
    
    user = db.query(models.User).filter(models.User.email == data.email).first()
    if user:
        user.password_hash = get_password_hash(data.new_password)
        db.commit()
    
    db.delete(otp_record)
    db.commit()
    
    return {"message": "Password reset successful"}
