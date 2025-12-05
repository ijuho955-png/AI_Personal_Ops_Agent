# LLM 요약기

import openai
import pdfplumber
from agent.config import SUMMARY_FOLDER, OPENAI_API_KEY
import os

openai.api_key = OPENAI_API_KEY

def extract_text(path):
    if path.endswith(".pdf"):
        with pdfplumber.open(path) as pdf:
            return "\n".join(page.extract_text() for page in pdf.pages)
    elif path.endswith(".txt"):
        return open(path, "r", encoding="utf-8").read()
    return ""

def summarize_file(path):
    text = extract_text(path)
    if not text:
        print("[경고] 텍스트 추출 실패")
        return
    
    prompt = f"다음 문서를 5줄로 핵심 요약해줘:\n{text[:4000]}"

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    summary = response.choices[0].message.content

    filename = os.path.basename(path).split('.')[0]
    out_path = f"{SUMMARY_FOLDER}/{filename}_summary.txt"

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(summary)

    print(f"요약 저장: {out_path}")