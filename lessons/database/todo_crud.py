# from http.client import HTTPException

# CRUD routes backed by a local SQLite database through SQLAlchemy.
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

# DATABASE URL
DATABASE_URL = "sqlite:///./test.db"

# Engine creation (DB Connection)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Session (For DB Operations)
SessionLocal = sessionmaker(bind=engine)


# Base (For Models)
Base = declarative_base()

# Table (Model)
class Todo(Base):
    __tablename__ = "todos"

    id= Column(Integer, primary_key=True, index=True)
    title=Column(String)
    completed=Column(String)

# Table Create
Base.metadata.create_all(bind=engine)

#  Dependency (will provide DB Session )
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create API
@app.post("/todos")
def create_todo(title: str, db: Session=Depends(get_db)):
    todo =  Todo(title = title, completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {
        "message": "Todo Created",
        "data" : todo
    }

# Read All Data
@app.get("/todos")
def get_todos(db: Session = Depends(get_db)):
    todos = db.query(Todo).all()
    return {
        "message" : "Data fetched!",
        "Total" : len(todos),
        "data" : todos
    }

@app.get("/todos/{todo_id}")
def todo_details(todo_id:int ,  db: Session = Depends(get_db)):
    todo_data = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo_data:
        raise HTTPException(status_code = 404, detail= "TODO Not Found!!")

    return {
        "message" : "Todo details fetched successfully!",
        "data" : todo_data
    }

#  Update Operation
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,title:str, db: Session= Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail= "TODO Not Found!!")

    todo.title = title
    db.commit()
    db.refresh(todo)
    return {
        "message" : "Todo updated successfully !",
        "data" : todo
    }

# Delete operation
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int , db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code = 404, detail= "TODO Not Found!!")


    db.delete(todo)
    db.commit()
    # db.refresh(todo)
    return {
        "message" : "Todo deleted successfully !",
        "data" : {}
    }