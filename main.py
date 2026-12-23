from calc.sorting import bubble, selection, insertion, counting, quick, merge, heap
from calc.arrays import generate
import time
a = generate(10000)
def funk(f_sort):
    g = a.copy()
    t = time.perf_counter()
    f_sort(g)
    t = time.perf_counter() - t
    print(f_sort, t)

funk(selection)
funk(insertion)
funk(counting)
funk(quick)
funk(merge)
funk(heap)
funk(bubble)


