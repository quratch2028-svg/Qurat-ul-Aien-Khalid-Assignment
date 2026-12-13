def insertion_sort(arr):
    count = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0:
            count += 1

            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key

    return count


sorted_data = [1, 2, 3, 4, 5]
reverse_data = [5, 4, 3, 2, 1]
random_data = [3, 1, 5, 2, 4]

print("Sorted Comparisons:", insertion_sort(sorted_data))
print("Reverse Comparisons:", insertion_sort(reverse_data))
print("Random Comparisons:", insertion_sort(random_data))