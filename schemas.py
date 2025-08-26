from pydantic import BaseModel

class UserCreate(BaseModel):
    account_number: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    account_number: str
    email: str
    quantity: float

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str