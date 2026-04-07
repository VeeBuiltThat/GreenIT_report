import time

start = time.perf_counter()
for _ in range(5000):
    s = ''
for _ in range(500):
    s += 'x'          # creates a new string object each time
end = time.perf_counter()
print((end - start) * 1000)