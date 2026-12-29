import time

your_time = int(input("Enter your time: "))

while your_time > 0:
    seconds = your_time % 60
    minutes = int((your_time / 60) % 60)
    hours = int((your_time / 3600))
    print(f"\r{hours:02}:{minutes:02}:{seconds:02}  ", end="", flush=True)
    time.sleep(1)
    your_time -= 1

print("\rTime's up!")