import time

values = list(range(1_000_000))
target = 888_888
start = time.perf_counter()
idx = -1
for i in range(len(values)):   # O(N) — up to 1,000,000 comparisons
    if values[i] == target:
        idx = i
    break
end = time.perf_counter()
print(idx, (end - start) * 1000)
