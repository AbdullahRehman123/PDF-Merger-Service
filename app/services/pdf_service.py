from pypdf import PdfWriter, PdfReader
from typing import List
from PIL import Image
import os

def image_to_pdf(image_path: str, output_path: str) -> str:
    """Convert image to PDF"""
    image = Image.open(image_path)
    
    # Convert RGBA to RGB if needed
    if image.mode == 'RGBA':
        image = image.convert('RGB')
    
    image.save(output_path, 'PDF')
    return output_path

def merge_pdf_files(file_paths: List[str], output_path: str) -> str:
    """Merge multiple PDF files into one"""
    pdf_writer = PdfWriter()
    
    for file_path in file_paths:
        pdf_reader = PdfReader(file_path)
        for page in pdf_reader.pages:
            pdf_writer.add_page(page)
    
    with open(output_path, 'wb') as output_file:
        pdf_writer.write(output_file)
    
    return output_path