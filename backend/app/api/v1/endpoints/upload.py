from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile
from app.utils.pdf_parser import extract_text

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = UPLOAD_DIR / file.filename

    contents = await file.read()

    if len(contents) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    with open(file_path, "wb") as f:
        f.write(contents)

    text = extract_text(str(file_path))

    return {
        "filename": file.filename,
        "size": len(contents),
        "characters": len(text),
        "preview": text[:500]
    }
