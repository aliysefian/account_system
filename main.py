from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
import schemas
import crud
import auth

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)

@app.post("/register", response_model=schemas.UserOut)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)

@app.post("/login", response_model=schemas.Token)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    db_user = crud.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    access_token = auth.create_access_token(data={"sub": db_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/quantity/{account_number}")
def get_quantity(account_number: str, db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(auth.get_current_user)):
    user = crud.get_user_by_account_number(db, account_number)
    if not user:
        raise HTTPException(status_code=404, detail="Account number not found")
    return {"account_number": user.account_number, "quantity": user.quantity}