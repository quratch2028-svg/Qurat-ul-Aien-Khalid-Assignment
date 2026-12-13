import time

numbers = list(range(10000))

# Linear Search
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

# Binary Search
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# Benchmark
queries = range(1000)

start = time.time()
for key in queries:
    linear_search(numbers, key)
end = time.time()
print("Linear Search Time:", end - start)

start = time.time()
for key in queries:
    binary_search(numbers, key)
end = time.time()
print("Binary Search Time:", end - start)