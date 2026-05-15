from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    full_name: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class OTPVerify(BaseModel):
    email: str
    otp_code: str

class PasswordReset(BaseModel):
    email: str
    otp_code: str
    new_password: str

class UserResponse(BaseModel):
    email: str
    full_name: str
    is_verified: bool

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
