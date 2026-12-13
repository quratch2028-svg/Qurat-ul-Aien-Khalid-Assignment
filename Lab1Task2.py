import random
import time

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def selection_sort(arr):
    for i in range(len(arr)):
        minimum = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[minimum]:
                minimum = j

        arr[i], arr[minimum] = arr[minimum], arr[i]

    return arr


numbers = [random.randint(1, 1000) for i in range(1000)]

# Insertion Sort
a = numbers.copy()
start = time.time()
insertion_sort(a)
print("Insertion Sort:", time.time() - start)

# Selection Sort
a = numbers.copy()
start = time.time()
selection_sort(a)
print("Selection Sort:", time.time() - start)

# Python Sort
a = numbers.copy()
start = time.time()
a.sort()
print("Python Sort:", time.time() - start)