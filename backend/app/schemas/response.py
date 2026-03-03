from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class ResumeInfo(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    job_intention: Optional[str] = None
    expected_salary: Optional[str] = None
    work_years: Optional[str] = None
    education: Optional[str] = None
    projects: Optional[List[Dict[str, Any]]] = []


class MatchResult(BaseModel):
    skill_match_rate: int = 0
    experience_relevance: int = 0
    overall_score: int = 0
    matched_skills: List[str] = []
    missing_skills: List[str] = []
    recommendation: str = ""


class ResumeResponse(BaseModel):
    resume_info: ResumeInfo
    match_result: MatchResult
    file_name: str
    cached: bool = False
