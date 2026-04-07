import time

total = 0
start = time.perf_counter()
for i in range(2_000_000):
    value = int(i)   # redundant int() call — i is already an int
total += value
end = time.perf_counter()
print(total, (end - start) * 1000)