import time

data = [1.0] * 5_000_000
factor = 1.0001
start = time.perf_counter()
for i in range(len(data)):
    data[i] *= factor
end = time.perf_counter()
print((end - start) * 1000)