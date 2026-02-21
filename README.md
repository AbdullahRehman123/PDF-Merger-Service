# PDF Merger Service

A FastAPI-based microservice that merges multiple PDFs and images into a single PDF document with a drag-and-drop web interface.

## Features

- ✅ Merge multiple PDF files
- ✅ Convert images (JPG, PNG) to PDF and merge
- ✅ Custom ordering of files
- ✅ Drag-and-drop web UI
- ✅ RESTful API endpoint
- ✅ File validation and error handling

## Tech Stack

- **Backend:** FastAPI, Python 3.8+
- **PDF Processing:** pypdf, Pillow
- **Frontend:** HTML, CSS, Vanilla JavaScript

## Installation
```bash
# Clone repository
git clone https://github.com/yourusername/pdf-merger-service.git
cd pdf-merger-service

# Install dependencies
pip install -r requirements.txt

# Run server
python app/main.py
```

Server runs on `http://localhost:8000`

## Usage

### Web Interface

1. Visit `http://localhost:8000`
2. Drag and drop files or click to upload
3. Reorder files if needed
4. Click "Merge Files"
5. Download merged PDF

### API Endpoint
```bash
POST /api/merge
```

**Request:**
```bash
curl -X POST "http://localhost:8000/api/merge" \
  -F "files=@file1.pdf" \
  -F "files=@file2.jpg" \
  -F "files=@file3.pdf" \
  -F "order=0,1,2" \
  --output merged.pdf
```

**Parameters:**
- `files`: Multiple files (PDF, JPG, PNG)
- `order`: Comma-separated indices (e.g., "0,1,2")

**Response:** Merged PDF file

## API Documentation

Interactive API docs available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Project Structure
```
pdf-merger-service/
├── app/
│   ├── main.py              # FastAPI application
│   ├── services/
│   │   └── pdf_service.py   # PDF merge logic
│   ├── utils/
│   │   └── file_handler.py  # File validation
│   └── templates/
│       └── index.html       # Web UI
├── uploads/                 # Temporary file storage
├── output/                  # Merged PDF output
├── requirements.txt
└── README.md
```

## Requirements
```
fastapi
uvicorn
pypdf
pillow
python-multipart
jinja2
```

## Limitations

- Maximum file size: 10MB per file
- Supported formats: PDF, JPG, JPEG, PNG
- Files are automatically cleaned up after merge

## License

MIT

## Author

Abdullah Rehman