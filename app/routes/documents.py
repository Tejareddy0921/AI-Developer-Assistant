from fastapi import APIRouter,UploadFile,File,HTTPException
from pathlib import Path
from markdown  import markdown

router = APIRouter(
    prefix="/documents",
    tags=["documents"]
)

UPLOAD_DIR = Path("uploads")

UPLOAD_DIR.mkdir(exist_ok=True)


ALLOWED_EXTENSIONS ={
    ".pdf",
    ".txt",
    ".docx",
    ".py",
    ".js",
    ".md"
    
}

@router.post("upload")
async def upload_documents(file:UploadFile = File(...)):
    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="File type not supported"
        )

    file_path = UPLOAD_DIR / file.filename

    contents = await file.read()

    with open(file_path, "wb") as f:
        f.write(contents)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "file_type": extension
    }