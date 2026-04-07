import time

total = 0
start = time.perf_counter()
for i in range(2_000_000):
    total += i       # direct use — no unnecessary wrapping
end = time.perf_counter()
print(total, (end - start) * 1000)
