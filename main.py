#3,5,1,7,6]
from calc.arrays import generate
a = generate(5,-1000,1000)
# for i in range(len(a)-1):
#     for j in range(len(a)-1-i):
#         if a[j] > a[j+1]:
#             a[j], a[j+1] = a[j+1], a[j]
#print(a)
from calc.sorting import counting
import time
g = a.copy()
start = time.perf_counter()
counting(g,-1000,1000)
elapsed = time.perf_counter() - start
print(g,' ', elapsed)

t = a.copy()
start = time.perf_counter()
counting(t,-10000,10000)
elapsed = time.perf_counter() - start
print(t,' ', elapsed)


