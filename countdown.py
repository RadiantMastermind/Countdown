import time

mytime2 = int(input("Enter the time in seconds: "))

for ffs2 in range(mytime2, 0, -1):  # increment backwards
    seconds = ffs2 % 60
    minutes = int(ffs2 / 60) % 60
    hors = int(ffs2 / 3600)
    print(f"Bomb will explode at: {hors:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("*** BOOM ***")