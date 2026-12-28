from pathlib import Path
import shutil
import uuid

from fastapi import UploadFile


UPLOAD_DIR = Path("/app/uploads")


class StorageService:

    @staticmethod
    def save(file: UploadFile):

        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

        extension = Path(file.filename).suffix

        filename = f"{uuid.uuid4()}{extension}"

        destination = UPLOAD_DIR / filename

        with destination.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return filename, str(destination)