import random
from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.models.user import User
from app.models.email_verification import EmailVerification
from app.services.email_service import send_otp_email
from app.schemas.auth_schema import SendOTPRequest, VerifyOTPRequest

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/send-otp")
def send_otp(payload: SendOTPRequest, db: Session = Depends(get_db)):

    email = payload.email
    otp = str(random.randint(100000, 999999))
    expires = datetime.utcnow() + timedelta(minutes=5)

    db.query(EmailVerification).filter(
        EmailVerification.email == email
    ).delete()

    record = EmailVerification(
        email=email,
        otp_code=otp,
        expires_at=expires
    )

    db.add(record)
    db.commit()

    send_otp_email(email, otp)

    return {"message": "OTP sent"}


@router.post("/verify-otp")
def verify_otp(payload: VerifyOTPRequest, db: Session = Depends(get_db)):

    record = db.query(EmailVerification).filter(
        EmailVerification.email == payload.email,
        EmailVerification.otp_code == payload.otp
    ).first()

    if not record:
        raise HTTPException(400, "Invalid OTP")

    if record.expires_at < datetime.utcnow():
        raise HTTPException(400, "OTP expired")

    user = db.query(User).filter(User.email == payload.email).first()

    if not user:
        user = User(email=payload.email)
        db.add(user)

    db.delete(record)
    db.commit()

    return {"message": "verified"}
