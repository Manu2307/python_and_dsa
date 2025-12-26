# sorted

# Duplicates
#Two Pointer Approach

def RemoveDuplicatesFromSortedArray(numbers):
    left = 0
    right = left + 1
    result = []
    result.append(numbers[left])
    while right < len(numbers):
        if numbers[right] != numbers[left]:
            result.append(numbers[right])
        right += 1
        left += 1
    return result


print(RemoveDuplicatesFromSortedArray([1, 1, 2, 3, 4, 4, 4, 5, 6, 6, 6, 6, 7]))



