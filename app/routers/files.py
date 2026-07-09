from fastapi import APIRouter, UploadFile, File, Form, Request
from pathlib import Path
from typing import List

from ..utils.pdf_processing import process_file
from .employee import get_unique_id

router = APIRouter()

path_name = Path("uploads")

@router.post("/get_file_and_id")
async def get_file_and_id(
    request: Request,
    user_id: int = Form(),
    filelist: List[UploadFile] = File()):

    db = request.app.state.client

    collection = db["company"]["employee"]

    user_record = collection.find_one({"id": user_id})
    if not user_record:
        return {"detail": "user not found"}

    user_folder = path_name / f"user_{user_id}"
    user_folder.mkdir(parents=True, exist_ok=True)

    file_data = []
    file_paths = []

    for uploaded_file in filelist:
        file_path = user_folder / uploaded_file.filename
        content = await uploaded_file.read()
        file_path.write_bytes(content)
        file_data.append({"file_name": uploaded_file.filename, "file_path": str(file_path)})
        file_paths.append(file_path)

    task_id = user_record.get("task_id")
    location = user_record.get("location")
    process_file(file_paths, location, request.app.state.vector_store)

    # Update existing employee document with file information
    collection.update_one(
        {"id": user_id},
        {
            "$push": {
                "files": {
                    "$each": file_data
                }
            }
        }
    )

    return {"user_id": user_id, "task_id": task_id, "message": "successful", "location": location}
