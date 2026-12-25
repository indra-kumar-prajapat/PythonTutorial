from fastapi import FastAPI, HTTPException, Header, Depends
from sqlalchemy.orm import create_session, Session,sessionmaker
from user_project.routes.user_db import get_db, User

app = FastAPI()

# Get All User
@app.get("/users")
def get_users(db : Session = Depends(get_db)):
    users = db.query(User).all()
    return {
        "message": "User list fetched!",
        "data": users
    }


@app.post("/users")
def add_user(user: User, db:Session = Depends(get_db)):
    db.add(user)
    db.commit()
    db.refresh(User)
    return {
        "message": "User Added Successfully!",
        "data": user.name
    }



