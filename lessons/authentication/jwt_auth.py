# A minimal signed-token demo; replace the demo key and login in real apps.
from fastapi import FastAPI, HTTPException, Header, Depends
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone


app = FastAPI()

SECRET_KEY = "my_secret"

ALGORITHM = "HS256"

# Create Token
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp": expire
    })
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token


# Login APi (Token generate)
@app.post("/login")
def login(username:str, password:str):
    if username != "admin" or password != "1234" :
        raise HTTPException(
            status_code=401,
            detail="Invalid username & password"
        )
    token = create_token({
        "sub" : username
    })
    return {
        "access_token" : token
    }

# Token Verification
def verify_token(token:str=Header(None)):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError as exc:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        ) from exc


# Protected Route
@app.get("/secure")
def secure_data(user= Depends(verify_token)):
    return  {
        "message" :" Secure Data Accesses",
        "data":  user
    }
