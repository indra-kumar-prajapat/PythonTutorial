# HTTP status codes, response models, and HTTPException examples.
from fastapi import FastAPI, status, HTTPException

# Response Model

app = FastAPI()

@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return {"message": "User Created"}



@app.get("/users")
def get_users():
    return {
        "status" : "success",
        "message" : "User Fetched",
        "data": {
            "name" : "Mohit",
            "age" : 24
        }
    }

@app.get("/users/{user_id}")
def get_user(user_id:int):
    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail='user Not Found'
        )
    return {
        "id" : 1,
        "name" : "Mohit"
    }


#
# class User(BaseModel):
#     name: str
#     age:int
#     password:str
#
# class UserResponse(BaseModel):
#     name:str
#     age:int
#
# @app.get("/user",response_model =  UserResponse )
# def get_user():
#     return {
#         "name" : "Mohit",
#         "age": 24,
#         "password" : "12345"
#     }
