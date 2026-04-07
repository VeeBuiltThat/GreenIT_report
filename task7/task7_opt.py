import time

start = time.perf_counter()
for _ in range(5000):
    chars = []
for _ in range(500):
    chars.append('x') # O(1) amortised list append
s = ''.join(chars)     # single allocation for final string
end = time.perf_counter()
print((end - start) * 1000)
