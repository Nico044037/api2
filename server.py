
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import os
import shutil

app = FastAPI()

STORAGE = "storage"
os.makedirs(STORAGE, exist_ok=True)

@app.get("/")
def root():
    return {"status": "Folder Sync API running"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    path = os.path.join(STORAGE, file.filename)
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"status": "uploaded", "file": file.filename}

@app.get("/files")
def list_files():
    return {"files": os.listdir(STORAGE)}

@app.get("/download/{filename}")
def download(filename: str):
    path = os.path.join(STORAGE, filename)
    if os.path.exists(path):
        return FileResponse(path, filename=filename)
    return {"error": "file not found"}
