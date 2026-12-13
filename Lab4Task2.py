def merge_lists(a, b):
    result = []

    i = 0
    j = 0

    while i < len(a) and j < len(b):

        if a[i] < b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    result.extend(a[i:])
    result.extend(b[j:])

    return result


list1 = [1, 3, 5, 7]
list2 = [2, 4, 6, 8]

merged = merge_lists(list1, list2)

print("Merged List:", merged)