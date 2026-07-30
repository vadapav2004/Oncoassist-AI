from pathlib import Path

from fastapi import APIRouter, File, UploadFile

from app.utils.pdf_parser import extract_text
from app.rag.ingest import ingest_report

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = UPLOAD_DIR / file.filename

    contents = await file.read()

    with open(file_path, "wb") as buffer:
        buffer.write(contents)

    text = extract_text(str(file_path))

    ingest_report(text)

    return {
        "filename": file.filename,
        "status": "uploaded successfully",
        "characters": len(text),
        "preview": text[:500]
    }
