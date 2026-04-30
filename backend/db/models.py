from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from .database import Base

class RequestLog(Base):
    __tablename__ = "requests_log"

    id = Column(Integer, primary_key=True, index=True)
    module_type = Column(String)
    input_data = Column(Text)
    prediction = Column(String)
    confidence = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    module_type = Column(String)
    input_data = Column(Text)
    prediction = Column(String)
    user_feedback = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
