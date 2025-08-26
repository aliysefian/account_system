from sqlalchemy.orm import Session
from models import User
from passlib.context import CryptContext
from fastapi import HTTPException
import schemas

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_user_by_account_number(db: Session, account_number: str):
    return db.query(User).filter(User.account_number == account_number).first()

def create_user(db: Session, user: schemas.UserCreate):
    if get_user_by_email(db, user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    if get_user_by_account_number(db, user.account_number):
        raise HTTPException(status_code=400, detail="Account number already registered")
    
    hashed_password = pwd_context.hash(user.password)
    db_user = User(
        account_number=user.account_number,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user:
        return False
    if not pwd_context.verify(password, user.hashed_password):
        return False
    return user