import time

c, d, e, f, g = 2.5, 9.0, 3.0, 4.0, 5.0
h = c * (d / e)          # computed ONCE before the loop
a_total = b_total = 0.0
start = time.perf_counter()
for _ in range(2_000_000):
    a_total += h * f     # reuses cached result
b_total += h * g
end = time.perf_counter()
print(a_total, b_total, (end - start)*1000)
# 60000000.0(a) 37.5(b) 240.4066...(execution time in miliseconds)
