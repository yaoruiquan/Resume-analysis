from pydantic import BaseModel
from typing import Optional


class ResumeUploadRequest(BaseModel):
    job_description: str
