import os
from fastapi import UploadFile, HTTPException

ALLOWED_EXTENSIONS = {'.pdf', '.jpg', '.jpeg', '.png'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

def validate_file(file: UploadFile) -> bool:
    """Validate file type and size"""
    ext = os.path.splitext(file.filename)[1].lower()
    
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, f"Invalid file type: {ext}")
    
    return True

async def save_upload_file(file: UploadFile, destination: str) -> str:
    """Save uploaded file to disk"""
    with open(destination, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    return destination