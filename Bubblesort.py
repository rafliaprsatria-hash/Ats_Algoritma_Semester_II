def bubble_sort_optimized(arr):
    n = len(arr)
    while n > 1:
        new_n = 0
        for i in range(1, n):
            if arr[i-1] > arr[i]:
                arr[i-1], arr[i] = arr[i], arr[i-1]
                new_n = i
        n = new_n
    return arr