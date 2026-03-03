# AI 智能简历分析系统 - 项目报告

## 📋 项目概述

| 项目 | 内容 |
|------|------|
| **项目名称** | AI Resume Analyzer |
| **项目地址** | https://github.com/yaoruiquan/Resume-analysis |
| **技术栈** | FastAPI + Streamlit + Redis + 通义千问 |
| **部署平台** | 阿里云函数计算 FC (Custom Container) |

---

## 🎯 功能清单

### ✅ 已完成

| 模块 | 功能 | 状态 |
|------|------|------|
| 简历上传 | PDF 文件上传 | ✅ |
| 简历解析 | PyMuPDF 多页文本提取 | ✅ |
| 文本清洗 | 去除冗余字符、分段处理 | ✅ |
| 信息提取 | AI 提取姓名、电话、邮箱等 | ✅ |
| 加分项 | 求职意向、期望薪资、学历背景、项目经历 | ✅ |
| 岗位匹配 | 技能匹配率、经验相关性评分 | ✅ |
| AI 评分 | 通义千问智能评分建议 | ✅ |
| 缓存机制 | Redis MD5 缓存 | ✅ |
| 前端界面 | Streamlit 交互页面 | ✅ |

---

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                    用户端 (Browser)                      │
│                    http://localhost:8501                │
└──────────────────────────┬──────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│                   Streamlit 前端                         │
│                   frontend/app.py                       │
└──────────────────────────┬──────────────────────────────┘
                           │ HTTP POST /api/v1/resume/upload
                           ▼
┌─────────────────────────────────────────────────────────┐
│                   FastAPI 后端                           │
│                   backend/app/main.py                    │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐    │
│  │ PDF 解析    │  │  LLM 调用   │  │  Redis 缓存 │    │
│  │ (PyMuPDF)   │  │ (通义千问)  │  │   (KVStore) │    │
│  └─────────────┘  └─────────────┘  └─────────────┘    │
└─────────────────────────────────────────────────────────┘
```

---

## 📁 项目结构

```
Resume-analysis/
├── backend/                      # FastAPI 后端
│   ├── app/
│   │   ├── api/v1/             # API 路由
│   │   │   ├── resume.py       # 简历上传接口
│   │   │   └── health.py       # 健康检查
│   │   ├── core/               # 核心配置
│   │   │   ├── config.py       # 环境变量配置
│   │   │   └── redis.py        # Redis 客户端
│   │   ├── schemas/            # Pydantic 模型
│   │   │   ├── request.py
│   │   │   └── response.py
│   │   ├── services/           # 业务逻辑
│   │   │   ├── pdf_parser.py   # PDF 文本提取
│   │   │   ├── text_cleaner.py # 文本清洗
│   │   │   └── llm_client.py   # 通义千问调用
│   │   └── main.py             # 应用入口
│   ├── .env.example            # 环境变量示例
│   ├── .env                    # 环境变量 (本地)
│   ├── Dockerfile              # 容器镜像
│   ├── s.yaml                  # Serverless Devs 配置
│   └── requirements.txt
│
├── frontend/                     # Streamlit 前端
│   ├── app.py                  # 主应用
│   ├── requirements.txt
│   └── .streamlit/config.toml
│
├── data/                        # 测试数据
│   └── 姚瑞泉v2.pdf
│
├── install.sh                   # Linux/Mac 安装脚本
├── install.bat                 # Windows 安装脚本
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🔧 环境配置

### 环境变量

| 变量名 | 说明 | 示例值 |
|--------|------|--------|
| `DASHSCOPE_API_KEY` | 阿里云通义千问 API Key | `sk-xxxxx` |
| `REDIS_HOST` | Redis 服务器地址 | `r-xxx.redis.rds.aliyuncs.com` |
| `REDIS_PORT` | Redis 端口 | `6379` |
| `REDIS_PASSWORD` | Redis 密码 | `xxxxxx` |
| `REDIS_DB` | Redis 数据库 | `0` |

---

## 📡 API 接口

### 1. 健康检查

```bash
GET /health
```

响应：
```json
{"status": "ok", "service": "resume-analysis"}
```

### 2. 简历上传与分析

```bash
POST /api/v1/resume/upload
Content-Type: multipart/form-data

参数：
- file: PDF 文件
- job_description: 岗位描述
```

响应：
```json
{
  "data": {
    "resume_info": {
      "name": "姚瑞泉",
      "phone": "18203244302",
      "email": "yaoruiquan4@gmail.com",
      "job_intention": "AI应用开发",
      "education": "浙大城市学院 硕士",
      "projects": [...]
    },
    "match_result": {
      "skill_match_rate": 85,
      "experience_relevance": 75,
      "overall_score": 80,
      "matched_skills": ["Python", "LangChain", ...],
      "missing_skills": ["Django", "Flask", ...],
      "recommendation": "建议进入面试环节"
    }
  },
  "cached": false
}
```

---

## 🚀 部署指南

### 1. 本地开发

```bash
# 后端
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export $(cat .env | grep -v '^#' | xargs)
python -m app.main

# 前端
cd frontend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

### 2. 部署到阿里云 FC

```bash
# 1. 构建 Docker 镜像
cd backend
docker build -t your-dockerhub/resume-backend:latest .

# 2. 推送到 Docker Hub
docker push your-dockerhub/resume-backend:latest

# 3. 修改 s.yaml 中的镜像地址

# 4. 部署
s deploy

# 5. 在 FC 控制台配置环境变量
```

### 3. 部署前端

**方案一：Streamlit Community Cloud**
- 推送到 GitHub
- 访问 https://share.streamlit.io

**方案二：Docker**
```bash
docker build -t your-dockerhub/resume-frontend:latest .
docker run -p 8501:8501 your-dockerhub/resume-frontend:latest
```

---

## 📊 测试结果

### 测试简历

- **文件**: `data/姚瑞泉v2.pdf`
- **岗位**: Python开发工程师

### 提取结果

| 字段 | 值 |
|------|-----|
| 姓名 | 姚瑞泉 |
| 电话 | 18203244302 |
| 邮箱 | yaoruiquan4@gmail.com |
| 求职意向 | AI应用开发 |
| 学历 | 浙大城市学院 硕士 |

### 匹配评分

| 指标 | 评分 |
|------|------|
| 技能匹配率 | 85% |
| 经验相关性 | 75% |
| 综合评分 | 80% |

### 匹配技能
Python, LangChain, Qwen, FAISS, Streamlit, SQLite, LangGraph, FastAPI, Qdrant, TypeScript, Next.js, RAG

### 缺失技能
Django, Flask, RESTful API 开发, Web框架, 数据库优化

---

## 📝 技术亮点

1. **PDF 解析**: 使用 PyMuPDF 支持多页 PDF 文本提取
2. **AI 提取**: 通义千问大模型自动提取结构化信息
3. **智能匹配**: 基于 LLM 的岗位匹配评分
4. **缓存机制**: Redis MD5 缓存避免重复计算
5. **Serverless**: 阿里云 FC Custom Container 部署

---

## 🔐 安全注意

- `.env` 文件已加入 `.gitignore`，不要提交到 GitHub
- 生产环境请设置 Redis 白名单
- API Key 请妥善保管，定期轮换

---

## 📄 开源协议

MIT License - 详见 [LICENSE](LICENSE)

---

## 👤 作者

- GitHub: [yaoruiquan](https://github.com/yaoruiquan)
- 项目: [Resume-analysis](https://github.com/yaoruiquan/Resume-analysis)

---

*报告生成时间: 2026-03-03*
