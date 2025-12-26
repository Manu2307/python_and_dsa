"""
42. Trapping Rain Water
Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.



Example 1:


Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map (black section) is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water (blue section) are being trapped.
"""



def trapping_rain_water(height):
    if not height or len(height) < 3:
        return 0
    n = len(height)
    max_left = max_right = 0
    trapped_water = 0

    left, right = 0 , n - 1
    while left < right:
        if height[left] < height[right]:
            if height[left] >= max_left:
                max_left = height[left]
            else:
                trapped_water += max_left - height[left]
            left += 1
        else:
            if height[right] >= max_right:
                max_right = height[right]
            else:
                trapped_water += max_right - height[right]
            right -= 1
    return trapped_water
print(trapping_rain_water([0,1,0,2,1,0,1,3,2,1,2,1]))