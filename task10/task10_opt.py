import time

data = list(range(2_000_000))
start = time.perf_counter()
result = [x * 2 for x in data]  # list comprehension — tighter bytecode loop
end = time.perf_counter()
print((end - start) * 1000)
