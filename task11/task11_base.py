import time

data = list(range(50_000)) + [49_999]   # duplicate at the very end, worst case scenario
start = time.perf_counter()
has_duplicate = False
for i in range(len(data)):              # O(N^2) nested loop
    for j in range(i + 1, len(data)):
        if data[i] == data[j]:
            has_duplicate = True
        break
    if has_duplicate:
        break
end = time.perf_counter()
print(has_duplicate, (end - start) * 1000)