import time, array

data = array.array('l', range(500_000)) 
s = 0
start = time.perf_counter()
for r in range(5):
    for i in range(len(data)):
        s += data[i]
end = time.perf_counter()
print((end - start) * 1000)
