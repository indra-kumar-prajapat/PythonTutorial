# OAuth2 password-form and bearer-token flow for learning purposes.
from fastapi import FastAPI, HTTPException, Depends
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext

app = FastAPI()

SECRET_KEY = "my_secret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing setup
pws_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Oauthsetup
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

# Dummy User
fake_user_db = {
    "admin":{
        "username":"admin",
        "hashed_password" : pws_context.hash("1234")
    }
}

#  Hash Password
def hash_password(password: str):
    return  pws_context.hash(password)


# Verify Password
def verify_password(plain_password, hashed_password):
    return pws_context.verify(plain_password, hashed_password)



# Create Token
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({
        "exp": expire
    })
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token


# Login APi (Token generate :OAuth2 Form)
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_user_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid Username or password"
        )
    access_token = create_token({"sub" : form_data.username})

    return {
        "access_token" : access_token,
        "token_type" : "bearer"
    }

#Verify token
def verify_token(token:str= Depends(oauth2_schema)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str | None  = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )
        return username
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="invalid token"
        )

# Protected Route
@app.get("/protected")
def protected_route(username= Depends(verify_token)):
    return  {
        "message" : f"Hello {username}, you have access to this protected route!",
        "user" : username
    }
