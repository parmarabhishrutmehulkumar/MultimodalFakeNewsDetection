from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from ..models.schemas import ImageResponse
from ..services.image_service import check_image
from ...db.database import get_db
from ...db.models import RequestLog

router = APIRouter(prefix="/api/image", tags=["image"])

@router.post("/check", response_model=ImageResponse)
async def verify_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    result = await check_image(file)
    
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
        
    # Log request
    log = RequestLog(
        module_type="image",
        input_data=file.filename,
        prediction=result["prediction"],
        confidence=result["confidence"]
    )
    db.add(log)
    db.commit()
    
    return result
