def binary_search(arr, val, start, end):
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == val:
            return mid + 1
        elif arr[mid] < val:
            start = mid + 1
        else:
            end = mid - 1
    return start


def binary_insertion_sort(arr):
    for i in range(1, len(arr)):
        val = arr[i]
        j = i - 1

        pos = binary_search(arr, val, 0, j)

        while j >= pos:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = val
    return arr