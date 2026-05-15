from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models import schemas
from ...db import models
from ..utils.auth_utils import get_current_user, get_db

router = APIRouter(prefix="/api/user", tags=["User Profile"])

@router.get("/me", response_model=schemas.UserResponse)
async def get_me(current_user: models.User = Depends(get_current_user)):
    return {
        "email": current_user.email,
        "full_name": current_user.full_name,
        "is_verified": bool(current_user.is_verified)
    }

@router.put("/update", response_model=schemas.UserResponse)
async def update_profile(
    data: schemas.UserCreate, # Reusing UserCreate for simplicity or create a subset
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    current_user.full_name = data.full_name
    # Optionally update password if provided
    if data.password:
        from ..utils.auth_utils import get_password_hash
        current_user.password_hash = get_password_hash(data.password)
    
    db.commit()
    db.refresh(current_user)
    return {
        "email": current_user.email,
        "full_name": current_user.full_name,
        "is_verified": bool(current_user.is_verified)
    }
