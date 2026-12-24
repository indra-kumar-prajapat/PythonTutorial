from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()

# Create the local destination directory before StaticFiles is mounted.

UPLOAD_DIR = "uploads"

if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)


# Step 2 - Static File Setup
# Uploaded files are served under /files/<filename>.
app.mount("/files", StaticFiles(directory=UPLOAD_DIR), name="files")

# Step 3: Upload file api
@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="File name is missing.",
        )

    # Keep the saved file inside the upload directory.
    file_name = Path(file.filename).name
    if file_name in {"", ".", ".."}:
        raise HTTPException(status_code=400, detail="Invalid file name.")
    file_path = os.path.join(UPLOAD_DIR, file_name)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        return {
            "message" : "File Uploaded successfully!",
            "fileName" : file_name,
            "file_url": f"/files/{file_name}"
        }


# Return the public URL for an uploaded file.
@app.get("/file-url/{file_name}")
def get_file(file_name : str):
    file_path = os.path.join(UPLOAD_DIR, file_name)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File Not Found!!"
        )
    return {
        "file_url": f"/files/{file_name}"
    }

@app.get("/")
def home():
    return {
        "message" : "File Uploaded api Running!!!"
    }