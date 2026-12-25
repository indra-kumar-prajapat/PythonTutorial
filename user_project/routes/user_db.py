from fastapi import FastAPI, HTTPException, Header
from sqlalchemy import Column, Integer, String, Engine, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import create_session,sessionmaker

import user_project
from user_project.models.user_model import UserModel, UserModelSecure


DIRECTORY = "user_project/users"

DATABASE_URL = "sqlite:///./users.db"

app = FastAPI()

engine = create_engine(DATABASE_URL,   connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind= engine)
Base = declarative_base()

#  Table Creation
class User(Base):
    __tablename__ = "users"

    name = Column(String)
    contact_number = Column(Integer,primary_key= True )
    email = Column(String )
    profile_pic = Column(String )
    address =  Column(String )


Base.metadata.create_all(bind= engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()













# =========

users  = []

# Get All User
@app.get("/users")
def get_users():
    return {
        "message" : "User list fetched!",
        "data": users
    }


@app.post("/users")
def add_user(user: UserModelSecure):
    data_json = user.model_dump()
    users.append(user)
    return {
        "message" : "User Added Successfully!",
        "data": user
    }



