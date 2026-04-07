import time

start = time.perf_counter()
s = 0
for i in range(5_000_000):
    s += (i << 3) >> 2  # bit shift equivalents
end = time.perf_counter()
print(f'Sum = {s}')
print(f'Time = {(end - start)*1000:.2f} ms')
