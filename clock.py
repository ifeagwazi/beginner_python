import time
import datetime

clock = datetime.datetime(2026, 12, 29, 16, 32, 24)
while True:
    add = clock + datetime.timedelta(seconds=1)
    time.sleep(1)
    print("\r" + add.strftime("%H:%M:%S"), end="", flush=True)
    clock = clock + datetime.timedelta(seconds=1)
