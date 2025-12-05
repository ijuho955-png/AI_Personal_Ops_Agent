# 설정값
from dotenv import load_dotenv
import os

load_dotenv()

# API키 읽기
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# 현재 파일 위치
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# 프로젝트 루트 경로
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

# 감시/요약/보고서 폴더
WATCH_FOLDER = os.path.join(PROJECT_ROOT, "data", "raw")
SUMMARY_FOLDER = os.path.join(PROJECT_ROOT, "data", "summaries")
REPORT_FOLDER = os.path.join(PROJECT_ROOT, "data", "reports")

# 절대경로로 변환
WATCH_FOLDER = os.path.abspath(WATCH_FOLDER)
SUMMARY_FOLDER = os.path.abspath(SUMMARY_FOLDER)
REPORT_FOLDER = os.path.abspath(REPORT_FOLDER)

# 매일 밤 8시 자동 보고서 생성
DAILY_RUN_TIME = "20:00"

# 디버깅용
print("📁 WATCH_FOLDER:", WATCH_FOLDER)
print("📁 SUMMARY_FOLDER:", SUMMARY_FOLDER)
print("📁 REPORT_FOLDER:", REPORT_FOLDER)