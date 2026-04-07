import time, math

N = 5_000_000
b = 0.75
a = [0.0] * N
start = time.perf_counter()
cos_b = math.cos(b)  # computed ONCE before the loop
for i in range(N):
    a[i] = i * math.pi * math.cos(b)  # math.cos(b) called N times
end = time.perf_counter()
print((end - start) * 1000)
