from pydantic import BaseModel
from datetime import datetime
from enum import Enum
from typing import Optional

class FileStatus(str, Enum):
    uploading = "uploading"
    processing = "processing"
    ready = "ready"
    failed = "failed"

class FileBase(BaseModel):
    filename: str

class FileResponse(FileBase):
    id: str
    status: FileStatus
    progress: int
    created_at: datetime

    class Config:
        orm_mode = True

class FileContentResponse(FileResponse):
    content: Optional[str] = None

class ProgressResponse(BaseModel):
    file_id: str
    status: FileStatus
    progress: int
