import time

values = [1] * 50_000
s = 0
start = time.perf_counter()
for r in range(200):
    for x in range(500):             # dense: first 500 elements sequentially
        s += values[x]
end = time.perf_counter()
print((end - start) * 1000)
