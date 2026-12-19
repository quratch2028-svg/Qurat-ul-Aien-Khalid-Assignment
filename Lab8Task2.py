import heapq
import random
import time

random.seed(10)

arr = [random.randint(1, 1000000)
       for i in range(1000000)]

# Top 10 using Min Heap
start = time.perf_counter()

top10 = heapq.nlargest(10, arr)

heap_time = time.perf_counter() - start

# Top 10 using Sorting
start = time.perf_counter()

sorted_top10 = sorted(arr, reverse=True)[:10]

sort_time = time.perf_counter() - start

print("Top 10 using Heap:", top10)
print("Top 10 using Sorting:", sorted_top10)

print("Heap Time:", heap_time)
print("Sorting Time:", sort_time)

print("Verified:", top10 == sorted_top10)