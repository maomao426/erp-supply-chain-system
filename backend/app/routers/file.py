from fastapi import APIRouter, UploadFile, File

router = APIRouter(prefix="/files", tags=["文件管理"])

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return {"message": "uploaded", "filename": file.filename}

@router.get("/download/{file_id}")
async def download_file(file_id: str):
    return {"file_id": file_id}
