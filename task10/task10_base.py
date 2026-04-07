import time

data = list(range(2_000_000))
start = time.perf_counter()
result = []
for x in data:
    result.append(x * 2)  # per-item Python-level append
end = time.perf_counter()
print((end - start) * 1000)