from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import FileResponse
from typing import List
import os
import uuid
from services.pdf_service import merge_pdf_files, image_to_pdf
from utils.file_handler import validate_file, save_upload_file
from pathlib import Path

app = FastAPI(title="PDF Merger Service")

templates = Jinja2Templates(directory="app/templates")

# Get project root directory (parent of app folder)
BASE_DIR = Path(__file__).parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "output"

templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))

# Create directories
UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/merge")
async def merge_pdfs(
    files: List[UploadFile] = File(...),
    order: str = Form(...)
):
    try:
        file_order = [int(i) for i in order.split(",")]
        
        if len(file_order) != len(files):
            raise HTTPException(400, "Order must match number of files")
        
        for file in files:
            validate_file(file)
        
        temp_files = []
        converted_pdfs = []
        unique_id = str(uuid.uuid4())
        
        # Save all files
        for idx, file in enumerate(files):
            temp_path = UPLOAD_DIR / f"{unique_id}_{idx}_{file.filename}"
            await save_upload_file(file, str(temp_path))
            temp_files.append(str(temp_path))
        
        # Reorder files
        ordered_files = [temp_files[i] for i in file_order]
        
        # Convert images to PDF and collect all PDFs
        for idx, file_path in enumerate(ordered_files):
            ext = os.path.splitext(file_path)[1].lower()
            
            if ext in ['.jpg', '.jpeg', '.png']:
                # Convert image to PDF
                pdf_path = str(UPLOAD_DIR / f"{unique_id}_converted_{idx}.pdf")
                image_to_pdf(file_path, pdf_path)
                converted_pdfs.append(pdf_path)
            elif ext == '.pdf':
                # Already PDF
                converted_pdfs.append(file_path)
        
        # Merge all PDFs
        output_path = str(OUTPUT_DIR / f"merged_{unique_id}.pdf")
        merge_pdf_files(converted_pdfs, output_path)
        
        # Cleanup all temp files
        for temp_file in temp_files:
            if os.path.exists(temp_file):
                os.remove(temp_file)
        
        # Cleanup converted PDFs
        for converted_file in converted_pdfs:
            if converted_file not in temp_files and os.path.exists(converted_file):
                os.remove(converted_file)
        
        return FileResponse(
            output_path,
            media_type="application/pdf",
            filename="merged.pdf"
        )
        
    except Exception as e:
        raise HTTPException(500, str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)