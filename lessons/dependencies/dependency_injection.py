# Dependencies let routes reuse request checks and shared logic.
from fastapi import FastAPI, Depends, Header, HTTPException

# Dependency Injection

app = FastAPI()

def verify_token(token: str = Header(None)):
    if token != 'mysecrettoken':
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return  {
        "user" : "Authorized User"
    }

@app.get("/secure-data")
def secure_data(user=Depends(verify_token)):
    return {
        "message" : "Secure data Accesses",
        "user":user
    }


# def common_logic():
#     return {
#         "message" " Common logic executed"
#     }
#
# @app.get("/home")
# def home(data= Depends(common_logic)):
#     return data

# def get_current_user():
#     return {
#         "User" : "Mohit"
#     }
#
# @app.get("/profile")
# def profile(user= Depends(get_current_user)):
#     return user
#
# @app.get("/dashboard")
# def profile(user= Depends(get_current_user)):
#     return user

