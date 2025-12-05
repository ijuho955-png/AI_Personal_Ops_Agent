# 전체 실행 파일
from agent.watcher import start_watcher
from agent.scheduler import start_scheduler
import threading
import time
import signal
import sys

running = True

def signal_handler(sig, frame):
    global running
    print("\n 종료 신호 감지! 프로그램을 종료합니다...")
    running = False
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)

if __name__ == "__main__":
    start_scheduler()

    t = threading.Thread(target=start_watcher, daemon=True)
    t.start()

    print("AI Personal Ops Agent  실행 중...")

    while running:
        time.sleep(1)