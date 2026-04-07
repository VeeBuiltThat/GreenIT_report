# The optimised bit-shifting approach was slightly slower than the baseline. 
# This result is specific to Python, as CPython adds fixed overhead to all operations, making multiplication and bit shifts perform similarly. 
# In compiled languages like Java or C, bit-shifting would typically be faster. 
# The observed improvement was negligible and within measurement noise.

import time

start = time.perf_counter()
s = 0
for i in range(5_000_000):
    s += (i * 8) // 4   # multiplication then division
end = time.perf_counter()
print(f'Sum = {s}')
print(f'Time = {(end - start)*1000:.2f} ms')
