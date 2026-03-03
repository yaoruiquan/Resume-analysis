import re


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[\x00-\x1f\x7f-\x9f]", "", text)
    text = re.sub(r"[^\u4e00-\u9fa5a-zA-Z0-9\s@.,;:!?()（）\-+/【】\[\]]", "", text)
    return text.strip()


def split_sections(text: str) -> dict:
    sections = {}
    patterns = {
        "education": r"(教育|学历|毕业)",
        "experience": r"(工作|经历|经验)",
        "project": r"(项目|项目经历)",
        "skill": r"(技能|专长|能力)",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            sections[key] = text[match.start() :]
    return sections
