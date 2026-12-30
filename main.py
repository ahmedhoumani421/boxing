
import time
from datetime import datetime

print("[1/5] Starting Python script...", flush=True)
time.sleep(2)

print("[2/5] Initializing variables...", flush=True)
number = 10
time.sleep(2)

print("[3/5] Processing data...", flush=True)

for i in range(1, number + 1):
    print(f"Processing item {i}/{number}", flush=True)
    time.sleep(1)

print("[4/5] Checking results...", flush=True)
time.sleep(2)

print("[5/5] Script completed successfully!", flush=True)
print("Finished at:", datetime.now(), flush=True)
