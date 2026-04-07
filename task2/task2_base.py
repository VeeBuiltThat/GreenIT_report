import time

c, d, e, f, g = 2.5, 9.0, 3.0, 4.0, 5.0
a_total = b_total = 0.0
# 30.0(a) 37.5(b) 261.9265...(end - start) * 1000
start = time.perf_counter()
for _ in range(2_000_000):
    a = c * (d / e) * f   # c*(d/e) computed twice per iteration
b = c * (d / e) * g
a_total += a
b_total += b
end = time.perf_counter()
print(a_total, b_total, (end - start)*1000)
