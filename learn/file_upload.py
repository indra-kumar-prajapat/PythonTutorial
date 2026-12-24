from fileinput import filename

from fastapi import  FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()

# Step 1 - Ensure Upload exist

UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)


# Step 2 - Static File Setup
# URL : HTTP://127.0.0.1:8080/FILES/FILENNAME
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")

# Step 3: Upload file api
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    file_name = file.filename
    file_path = os.path.join(UPLOAD_DIR, file_name)

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="file Not Selected!!"
        )
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        return {
            "message" : "File Uploaded successfully!",
            "fileName" : file_name,
            "file_url": f"http://127.0.0.1:8080/files/{file_name}"
        }


# Step 4: Get File Url APi
@app.get("/files/{file_name}")
def get_file(file_name : str):
    file_path = os.path.join(UPLOAD_DIR, file_name)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File Not Found!!"
        )
    return {
        "file_url": f"http://127.0.0.1:8080/files/{file_name}"
    }

@app.get("/")
def home():
    return {
        "message" : "File Uploaded api Running!!!"
    }