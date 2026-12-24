
# SQLite's standard-library driver can create a small local database.
import sqlite3
from fastapi import FastAPI

# SqLite & SQLAlchemy

app = FastAPI()
conn = sqlite3.connect("./test.db", check_same_thread=False)

cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS todos (
        id INTEGER PRIMARY KEY,
        title TEXT, 
        completed TEXT)
""")

conn.commit()

@app.get('/home')
def home():
    return {
        "message": "SQLite Connected fine"
    }