def BinarySearch(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
print(BinarySearch([1, 4, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7], 6))