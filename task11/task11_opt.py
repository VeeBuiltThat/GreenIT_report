import time

data = list(range(50_000)) + [49_999]   # same input
start = time.perf_counter()
seen = set()
has_duplicate = False
for x in data:                          # O(N) single pass with set
    if x in seen:
        has_duplicate = True
    break
seen.add(x)
end = time.perf_counter()
print(has_duplicate, (end - start) * 1000)
