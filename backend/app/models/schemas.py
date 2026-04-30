from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class NewsRequest(BaseModel):
    text: str = Field(..., min_length=10)

class ProfileRequest(BaseModel):
    username: str
    bio: Optional[str] = ""
    followers: int = 0
    following: int = 0
    posts: int = 0
    account_age_days: int = 0
    has_profile_pic: bool = True

class NewsResponse(BaseModel):
    prediction: str
    confidence: float
    explanation: List[str]
    sources: Optional[List[dict]] = []

class ProfileResponse(BaseModel):
    prediction: str
    risk_score: int
    confidence: float
    explanation: List[str]

class ImageResponse(BaseModel):
    prediction: str
    confidence: float
    ela_score: Optional[float] = None

class FeedbackRequest(BaseModel):
    module_type: str
    input_data: str
    prediction: str
    user_feedback: str
