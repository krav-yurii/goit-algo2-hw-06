import time
import json
import hyperloglog
import pandas as pd

log_file_path = "lms-stage-access.log"

def exact_count_ips(file_path):
    unique_ips = set()
    with open(file_path, "r") as file:
        for line in file:
            try:
                data = json.loads(line)
                ip = data.get("remote_addr")
                if ip:
                    unique_ips.add(ip)
            except json.JSONDecodeError:
                continue
    return len(unique_ips)

def hyperloglog_count_ips(file_path, error_rate=0.01):
    hll = hyperloglog.HyperLogLog(error_rate)
    count = 0
    with open(file_path, "r") as file:
        for line in file:
            try:
                data = json.loads(line)
                ip = data.get("remote_addr")
                if ip:
                    hll.add(ip)
                    count += 1
            except json.JSONDecodeError:
                continue
    return len(hll)

start = time.time()
exact = exact_count_ips(log_file_path)
t1 = time.time() - start

start = time.time()
approx = hyperloglog_count_ips(log_file_path)
t2 = time.time() - start

df = pd.DataFrame({
    "Метод": ["Точний підрахунок", "HyperLogLog"],
    "Унікальні елементи": [exact, approx],
    "Час виконання (сек.)": [round(t1, 4), round(t2, 4)]
})
print(df)