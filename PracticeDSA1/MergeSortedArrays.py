###Merge Sorted Arrrays
##using two pointer approach

def merge_sorted_arrays(arr1, arr2):
    i = j = 0
    arr1_len, arr2_len = len(arr1) - 1, len(arr2) - 1
    result = []
    while i <= arr1_len and j <= arr2_len:
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    while i <= arr1_len:
        result.append(arr1[i])
        i += 1
    while j <= arr2_len:
        result.append(arr2[j])
        j += 1
    return result
print(merge_sorted_arrays([1,3, 5], [4, 5, 6]))

