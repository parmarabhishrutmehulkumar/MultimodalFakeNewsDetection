from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..models.schemas import NewsRequest, NewsResponse
from ..services.news_service import check_news
from ...db.database import get_db
from ...db.models import RequestLog

router = APIRouter(prefix="/api/news", tags=["news"])

@router.post("/check", response_model=NewsResponse)
async def verify_news(request: NewsRequest, db: Session = Depends(get_db)):
    result = check_news(request.text)
    
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
        
    # Log request
    log = RequestLog(
        module_type="news",
        input_data=request.text[:500], # Truncate for DB
        prediction=result["prediction"],
        confidence=result["confidence"]
    )
    db.add(log)
    db.commit()
    
    return result
