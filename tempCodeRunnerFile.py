def findMaxAverage(nums, k):
    n = len(nums)
    if n==1:
        return float(nums[0])
    if n==0:
        return 0
    left = 0
    right = k
    total = sum(nums[:k])
    maxi = total/k
    while right < n:
        total = total+nums[right]-nums[left]
        maxi = max(maxi,total/k)
        right+=1
        left+=1
    return maxi
print(findMaxAverage([],4))