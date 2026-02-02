from pydantic import BaseModel, constr
from typing import List, Optional

class UserCreate(BaseModel):
    username: constr(min_length=3, max_length=50)
    email: constr(regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    password: constr(min_length=8)

class UserResponse(BaseModel):
    id: int
    username: str
    email: str

class PasswordCreate(BaseModel):
    title: constr(min_length=1, max_length=100)
    password: constr(min_length=8)

class PasswordResponse(BaseModel):
    id: int
    title: str
    password: str

class PasswordListResponse(BaseModel):
    passwords: List[PasswordResponse]

class UserLogin(BaseModel):
    username: str
    password: str

class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class PasswordUpdate(BaseModel):
    title: Optional[constr(min_length=1, max_length=100)]
    password: Optional[constr(min_length=8)]