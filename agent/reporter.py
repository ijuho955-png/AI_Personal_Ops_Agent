# 일간/주간 보고서 생성
import datetime
from agent.config import SUMMARY_FOLDER, REPORT_FOLDER
import os

def generate_daily_report():
    today = datetime.date.today()
    summaries = []

    for file in os.listdir(SUMMARY_FOLDER):
        path = os.path.join(SUMMARY_FOLDER, file)
        with open(path, "r", encoding="utf-8") as f:
            summaries.append(f"### {file}\n" + f.read() + "\n")

    content = f"""
# 일일 자동 보고서 - {today}

아래는 오늘 생성된 문서 요약입니다.

{''.join(summaries)}
"""

    out_path = f"{REPORT_FOLDER}/report_{today}.md"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"보고서 생성 완료: {out_path}")
    return out_path