# 자동 스케줄링

from apscheduler.schedulers.background import BackgroundScheduler
from agent.reporter import generate_daily_report
from agent.config import DAILY_RUN_TIME

def start_scheduler():
    sched = BackgroundScheduler()
    sched.add_job(generate_daily_report, "cron", hour=DAILY_RUN_TIME.split(":")[0], minute=DAILY_RUN_TIME.split(":")[1])
    sched.start()
    print(f"매일 {DAILY_RUN_TIME} 보고서 자동 생성 스케줄러 시작")
    