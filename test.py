import sys
from time import sleep

print("LINE 1")
print("LINE 2")
print("LINE 3")
print("LINE 4")
print("LINE 5")

frame = 0

while True:
    sys.stdout.write("\033[5A")

    for i in range(5):
        sys.stdout.write(f"\rFRAME {frame} | LINE {i + 1}\033[K\n")

    sys.stdout.flush()
    frame += 1
    sleep(0.2)