import streamlit as st
import requests

st.set_page_config(page_title="智能简历分析系统", page_icon="📄", layout="wide")

st.title("📄 AI 智能简历分析系统")
st.markdown("上传简历 PDF，输入岗位描述，获取 AI 评分匹配")

API_BASE = st.text_input(
    "API 地址",
    value="http://localhost:8000",
    help="请输入阿里云FC的访问地址",
)

with st.sidebar:
    st.header("使用说明")
    st.markdown("""
    1. 上传 PDF 格式的简历
    2. 输入岗位描述 (JD)
    3. 点击"开始分析"按钮
    4. 查看 AI 分析结果
    """)

uploaded_file = st.file_uploader("选择 PDF 简历", type=["pdf"])

job_description = st.text_area(
    "输入岗位描述 (JD)",
    height=150,
    placeholder="例如：要求3年以上Python开发经验，熟悉FastAPI、Redis...",
)

if st.button("开始分析", type="primary"):
    if uploaded_file is None:
        st.error("请上传简历文件")
    elif not job_description.strip():
        st.error("请输入岗位描述")
    else:
        with st.spinner("🤔 AI 正在分析中，请稍候..."):
            try:
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf",
                    )
                }
                data = {"job_description": job_description}

                response = requests.post(
                    f"{API_BASE}/api/v1/resume/upload",
                    files=files,
                    data=data,
                    timeout=180,
                )

                if response.status_code == 200:
                    result = response.json()

                    if result.get("cached"):
                        st.info("📦 结果来自缓存")

                    data = result.get("data", {})
                    resume_info = data.get("resume_info", {})
                    match_result = data.get("match_result", {})

                    st.divider()

                    col1, col2 = st.columns([1, 2])

                    with col1:
                        st.subheader("📋 简历信息")
                        st.markdown(f"**姓名:** {resume_info.get('name', '未知')}")
                        st.markdown(f"**电话:** {resume_info.get('phone', '未知')}")
                        st.markdown(f"**邮箱:** {resume_info.get('email', '未知')}")
                        st.markdown(f"**地址:** {resume_info.get('address', '未知')}")
                        st.markdown("---")
                        st.markdown(
                            f"**求职意向:** {resume_info.get('job_intention', '未知')}"
                        )
                        st.markdown(
                            f"**期望薪资:** {resume_info.get('expected_salary', '未知')}"
                        )
                        st.markdown(
                            f"**工作年限:** {resume_info.get('work_years', '未知')}"
                        )
                        st.markdown(
                            f"**学历背景:** {resume_info.get('education', '未知')}"
                        )

                    with col2:
                        st.subheader("🎯 匹配评分")

                        col_a, col_b, col_c = st.columns(3)
                        col_a.metric(
                            "技能匹配率", f"{match_result.get('skill_match_rate', 0)}%"
                        )
                        col_b.metric(
                            "经验相关性",
                            f"{match_result.get('experience_relevance', 0)}%",
                        )
                        col_c.metric(
                            "综合评分", f"{match_result.get('overall_score', 0)}%"
                        )

                        st.subheader("✅ 匹配的技能")
                        matched = match_result.get("matched_skills", [])
                        if matched:
                            st.success(", ".join(matched))
                        else:
                            st.info("暂无匹配技能")

                        st.subheader("❌ 缺失的技能")
                        missing = match_result.get("missing_skills", [])
                        if missing:
                            st.error(", ".join(missing))
                        else:
                            st.info("暂无缺失技能")

                        st.subheader("💡 建议")
                        st.info(match_result.get("recommendation", "暂无建议"))

                else:
                    st.error(f"请求失败: {response.status_code}")

            except requests.exceptions.Timeout:
                st.error("请求超时，请稍后重试")
            except Exception as e:
                st.error(f"分析失败: {str(e)}")
