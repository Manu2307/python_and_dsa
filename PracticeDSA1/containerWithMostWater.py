#container with most water
#height = [1,8,6,2,5,4,8,3,7]

def ContainerWithMostWater(heights):
    left , right = 0,  len(heights) - 1
    maxi = float('-inf')
    while left <= right:
        maxi = max(maxi, (right - left) * min(heights[left], heights[right]))
        if left < right:
            left += 1
        else:
            right -= 1
    return maxi
print(ContainerWithMostWater([1,8,6,2,5,4,8,3,7]))

