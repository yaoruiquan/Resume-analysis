import os
import json
import dashscope
from dashscope import Generation
from app.core.config import settings

dashscope.api_key = settings.DASHSCOPE_API_KEY

EXTRACT_PROMPT = """你是一个简历分析专家。请从以下简历文本中提取结构化信息。

要求以 Python dict 格式返回，包含以下字段：
- name: 姓名 (string)
- phone: 电话 (string)
- email: 邮箱 (string)
- address: 地址 (string)
- job_intention: 求职意向 (string)
- expected_salary: 期望薪资 (string)
- work_years: 工作年限 (string)
- education: 学历背景 (string)
- projects: 项目经历 (array of objects: [{{"name", "role", "description"}}])

简历文本：
{resume_text}

请直接返回 Python dict 格式，不要其他内容："""

MATCH_PROMPT = """你是一个招聘专家。请根据以下简历信息和岗位描述进行匹配评分。

简历信息：
{resume_json}

岗位描述：
{job_description}

请以 Python dict 格式返回评分结果：
- skill_match_rate: 技能匹配率 (0-100的整数)
- experience_relevance: 经验相关性 (0-100的整数)
- overall_score: 综合评分 (0-100的整数)
- matched_skills: 匹配的技能列表 (array of strings)
- missing_skills: 缺失的技能列表 (array of strings)
- recommendation: 建议 (string)

请直接返回 Python dict 格式，不要其他内容："""


def call_qwen(prompt: str) -> dict:
    try:
        response = Generation.call(
            model="qwen-turbo", prompt=prompt, result_format="message"
        )
        if response.status_code == 200:
            content = response.output.choices[0].message.content
            return eval(content)
        else:
            return {"error": response.message}
    except Exception as e:
        return {"error": str(e)}


def extract_resume_info(resume_text: str) -> dict:
    prompt = EXTRACT_PROMPT.format(resume_text=resume_text)
    return call_qwen(prompt)


def match_resume_with_job(resume_info: dict, job_description: str) -> dict:
    prompt = MATCH_PROMPT.format(
        resume_json=str(resume_info), job_description=job_description
    )
    return call_qwen(prompt)
