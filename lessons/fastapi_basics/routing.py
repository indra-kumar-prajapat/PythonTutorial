# Query parameters and basic route definitions.
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello world from fastapi venv"}

# Home Route
@app.get("/about")
def about():
    return {"message": "This is about page"}


@app.get("/users")
def get_users(user_id):
    return {"user_id" : user_id}

@app.get("/items")
def get_items(name: str | None = None, price: int = 0):
    return {"name" : name, "price" : price}

