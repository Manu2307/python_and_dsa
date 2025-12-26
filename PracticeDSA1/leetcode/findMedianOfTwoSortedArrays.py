def findMedianOfTwoSortedArrays(input1, input2):
    input3 = input1 + input2
    input3.sort()
    length = len(input3)
    mid = length // 2
    if length % 2 == 0:
        median = (input3[mid - 1] + input3[mid]) / 2
    else:
        median = input3[mid]
    return median
print(findMedianOfTwoSortedArrays([1, 5, 6], [2, 4, 9]))
