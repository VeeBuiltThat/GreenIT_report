import time

values = [1] * 50_000
s = 0
start = time.perf_counter()
for r in range(200):
    for x in range(0, 50_000, 100):  # sparse: every 100th element
        s += values[x]
end = time.perf_counter()
print((end - start) * 1000)