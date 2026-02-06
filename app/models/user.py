from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from app.db.base import Base  # This now points to our new file

class User(Base):
    __tablename__ = "users"
    # ... rest of the code stays the same as before ...

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    
    # Academic Info
    form_level = Column(Integer, default=4) # e.g., Form 2, 3, or 4
    school_name = Column(String, nullable=True)

    # Gamification Core (V1)
    total_xp = Column(Integer, default=0)
    current_streak = Column(Integer, default=0)
    highest_streak = Column(Integer, default=0)
    last_activity_date = Column(DateTime(timezone=True), onupdate=func.now())
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())