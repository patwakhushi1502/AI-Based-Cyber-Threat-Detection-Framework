from fastapi import APIRouter, UploadFile, File, HTTPException

from services.upload_service import UploadService
from utils.file_handler import FileHandler

router = APIRouter(
    prefix="/upload",
    tags=["CSV Upload"]
)

upload_service = UploadService()
file_handler = FileHandler()


@router.post("/csv")
async def upload_csv(file: UploadFile = File(...)):

    try:

        saved_file = file_handler.save_file(file)

        result = upload_service.process_csv(
            saved_file
        )

        return {

            "status": "success",

            "filename": file.filename,

            "dataset_summary": result["report"]

        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )