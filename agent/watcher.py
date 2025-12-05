# 폴더 감시 기능

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
from agent.summarizer import summarize_file
from agent.config import WATCH_FOLDER

class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"[감지] 새로운 파일: {event.src_path}")
            summarize_file(event.src_path)

def start_watcher():
    observer = Observer()
    handler = FileHandler()
    observer.schedule(handler, WATCH_FOLDER, recursive=False)
    observer.start()
    print("폴더 감시 시작")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()
    observer.join()