import datetime

class Logger:
    @staticmethod
    def log(msg: str):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"[{now}] [POC] {msg}")