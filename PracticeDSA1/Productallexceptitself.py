# def productexceptitself(nums):
#     result = []
#     for i in range(len(nums)):
#         product = 1
#         for j in range(len(nums)):
#             if j == i:
#                 continue
#             product = product * nums[j]
#         result.append(product)
#     return result
# print(productexceptitself([1, 2, 3, 4]))
#



def product_except_self(nums):
    n = len(nums)
    left = [1] * n
    right = [1] * n
    result = [1] * n
    for i in range(1, n):
        left[i] = left[i - 1] * nums[i - 1]  ##[1, 1, 2, 6]
    for j in range(n - 2, -1, -1):
        right[j] = right[j + 1] * nums[j + 1] ##[24 ,12,4, 1]
    for i in range(n):
        result[i] = left[i] * right[i]
    return result
print(product_except_self([1, 2, 3, 4]))