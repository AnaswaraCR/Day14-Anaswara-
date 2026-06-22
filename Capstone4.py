import os

# -------------------------------
# CREATE FOLDER STRUCTURE
# -------------------------------
os.makedirs("capstone/data", exist_ok=True)

# -------------------------------
# FILE CONTENTS
# -------------------------------

gitignore_content = """# Environment
.env

# Python
_pycache_/
*.pyc

# Virtual env
venv/

# ChromaDB
chroma_db/

# OS files
.DS_Store

# Streamlit
.streamlit/
"""

readme_content = """# Employee Onboarding Q&A (RAG App)

A web app that answers questions from uploaded company documents using retrieval-augmented generation.

## Status
🚧 In progress — Capstone project, Day 1 of 4

## How it works
[Coming soon]

## Setup
[Coming soon]

## Features
[Coming soon]

## Architecture
[Coming soon]
"""

requirements_content = """streamlit
chromadb
google-genai
PyPDF2
sentence-transformers
python-dotenv
"""

app_content = """import streamlit as st

st.title("📄 Document Q&A App")
st.write("🚧 App under development...")
"""

env_content = """GOOGLE_API_KEY=your_api_key_here"""

# -------------------------------
# WRITE FILES
# -------------------------------

files = {
    "capstone/.gitignore": gitignore_content,
    "capstone/README.md": readme_content,
    "capstone/requirements.txt": requirements_content,
    "capstone/app.py": app_content,
    "capstone/.env": env_content,
}

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("✅ Capstone repo structure created successfully!")