import heapq
from typing import List


def heap_pop(heap: List[int]) -> List[int]:

    res = []
    heap_in = []
    for ele in heap:
        heapq.heappush(heap_in, ele)

    
    while heap_in:
        res.append(heapq.heappop(heap_in))

    return res


# do not modify below this line
print(heap_pop([1, 2, 3]))
print(heap_pop([1, 3, 2]))
print(heap_pop([6, 7, 8, 12, 9, 10]))
