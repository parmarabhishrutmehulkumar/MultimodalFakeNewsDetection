from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..models.schemas import FeedbackRequest
from ...db.database import get_db
from ...db.models import Feedback

router = APIRouter(prefix="/api/feedback", tags=["feedback"])

@router.post("")
async def submit_feedback(request: FeedbackRequest, db: Session = Depends(get_db)):
    feedback = Feedback(
        module_type=request.module_type,
        input_data=request.input_data,
        prediction=request.prediction,
        user_feedback=request.user_feedback
    )
    db.add(feedback)
    db.commit()
    return {"status": "success", "message": "Feedback received"}
