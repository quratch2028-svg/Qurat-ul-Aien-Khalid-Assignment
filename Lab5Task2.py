import random
import time


def quick_sort(arr, method):
    if len(arr) <= 1:
        return arr

    if method == "first":
        pivot = arr[0]

    elif method == "random":
        pivot = random.choice(arr)

    else:
        values = [arr[0], arr[len(arr) // 2], arr[-1]]
        pivot = sorted(values)[1]

    left = []
    right = []

    for x in arr:
        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)

    return quick_sort(left, method) + [pivot] + quick_sort(right, method)


numbers = list(range(1000))

for method in ["first", "random", "median"]:
    start = time.time()

    result = quick_sort(numbers.copy(), method)

    end = time.time()

    print(method, "Time:", end - start)