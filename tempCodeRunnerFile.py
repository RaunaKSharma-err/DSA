def maxArea(height):
    left = 0
    right = len(height) - 1
    maxi = 0
    while left < right:
        area = (right - left) * min(height[left], height[right])
        maxi = max(maxi, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return maxi

print(maxArea([1,1]))