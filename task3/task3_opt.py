import time, math

N = 5_000_000
b = 0.75
a = [0.0] * N
factor = math.pi * math.cos(b)       # computed once outside loop
start = time.perf_counter()
for i in range(N):
    a[i] = i * factor                # only one multiplication per iteration
end = time.perf_counter()
print((end - start) * 1000)
