# Restrict browser requests to the configured frontend origin.
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allowed Origins (Front-end URL)
origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_headers = ["*"],
    allow_methods = ["*"], #GET, put post delete
)

@app.get("/")
def home():
    return {
        "message" : "CORS ENABLED API"
    }