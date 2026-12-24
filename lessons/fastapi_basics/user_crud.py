# In-memory user collection for practicing create and update routes.
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

#  Max all inputs

users = []

class User(BaseModel):
    name: str
    age:int

@app.post("/users")
def create_user(user:User):
    users.append(user)
    return {
        "message" : "User Created",
        "data" : user
    }

@app.put("/users/{user_id}")
def update_user(user_id:int, user: User, notify: bool = False):
    if 0 <= user_id < len(users):
        users[user_id] = user
        return {
            "message": "User Updated",
            "notify": notify,
            "data": user
        }
    return {
        "error" : "User Not Found!!"
    }