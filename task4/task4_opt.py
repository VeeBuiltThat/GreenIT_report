import time

data = [1.0] * 5_000_000
factor = 1.0001
start = time.perf_counter()
for i in range(0, len(data), 2):      # step by 2 — unrolled
    data[i] *= factor
if i + 1 < len(data):
    data[i + 1] *= factor
end = time.perf_counter()
print((end - start) * 1000)
