from pydantic import BaseModel, EmailStr



class UserModel(BaseModel):
    name: str
    contact_number: int
    email: EmailStr
    profile_pic:str
    address: str
    password:str
    access_token:str

class UserModelSecure(BaseModel):
    name: str
    contact_number: int | None = None
    email: EmailStr  | None = None
    profile_pic:str | None = None
    address: str | None = None



