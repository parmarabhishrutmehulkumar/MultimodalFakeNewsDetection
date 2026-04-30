from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models.schemas import ProfileRequest, ProfileResponse
from ..services.profile_service import check_profile
from ...db.database import get_db
from ...db.models import RequestLog

router = APIRouter(prefix="/api/profile", tags=["profile"])

@router.post("/check", response_model=ProfileResponse)
async def verify_profile(request: ProfileRequest, db: Session = Depends(get_db)):
    result = check_profile(request.dict())
    
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
        
    # Log request
    log = RequestLog(
        module_type="profile",
        input_data=request.username,
        prediction=result["prediction"],
        confidence=result["confidence"]
    )
    db.add(log)
    db.commit()
    
    return result
