import bisect, time

values = list(range(1_000_000))
target = 888_888
start = time.perf_counter()
idx = bisect.bisect_left(values, target)  # O(log N) — ~20 comparisons
end = time.perf_counter()
print(idx, (end - start) * 1000)
