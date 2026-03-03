from fastapi import APIRouter, UploadFile, File, Form
from typing import Optional
import json as json_lib
from app.schemas.response import ResumeResponse
from app.services.pdf_parser import extract_text_from_pdf
from app.services.text_cleaner import clean_text
from app.services.llm_client import extract_resume_info, match_resume_with_job
from app.core.redis import get_cache, set_cache, compute_md5

router = APIRouter()


@router.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...), job_description: str = Form(...)):
    try:
        file_bytes = await file.read()

        md5_hash = compute_md5(file_bytes)
        cached = get_cache(md5_hash)
        if cached:
            return {"data": cached, "cached": True}

        raw_text = extract_text_from_pdf(file_bytes)
        clean_text_result = clean_text(raw_text)

        resume_info = extract_resume_info(clean_text_result)

        match_result = match_resume_with_job(resume_info, job_description)

        result = {
            "resume_info": resume_info,
            "match_result": match_result,
            "file_name": file.filename,
        }

        set_cache(md5_hash, result)

        return {"data": result, "cached": False}
    except Exception as e:
        return {"error": str(e)}


@router.get("/resume/health")
async def health_check():
    return {"status": "ok"}
