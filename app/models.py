from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    phone = Column(String(20), default="")
    devotee_level = Column(String(100), nullable=False)
    facilitator_name = Column(String(255), default="")
    registered_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    sadhna_records = relationship("SadhnaRecord", back_populates="user")
    reset_tokens = relationship("PasswordResetToken", back_populates="user")


class SadhnaRecord(Base):
    __tablename__ = "sadhna_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    date = Column(String(10), nullable=False)  # YYYY-MM-DD
    name = Column(String(255), default="")
    prev_sleep = Column(String(10), default="")
    wake_up = Column(String(10), default="")
    rounds = Column(Integer, default=0)
    chant_end = Column(String(10), default="")
    chant_duration = Column(Integer, default=0)
    rest_duration = Column(Integer, default=0)
    hearing_topic = Column(String(500), default="")
    hearing_duration = Column(Integer, default=0)
    reading_topic = Column(String(500), default="")
    reading_duration = Column(Integer, default=0)
    seva_detail = Column(String(500), default="")
    seva_duration = Column(Integer, default=0)
    comments = Column(Text, default="")
    submitted_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="sadhna_records")


class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    token = Column(String(100), unique=True, index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    used = Column(Boolean, default=False)

    # Relationships
    user = relationship("User", back_populates="reset_tokens")
