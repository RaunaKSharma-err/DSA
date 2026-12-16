def longestSubarray(nums):
    change=True
    count=1 
    maxi=0
    for i in range(1,len(nums)):
        if nums[i-1] <= nums[i]:
            count+=1
        else:
            if i+1 == len(nums)-2:
                maxi = max(maxi,count+1)
                return maxi
            if nums[i-1] <= nums[i+1] and change==True:
                count+=1
                change=False
            else:
                if change:
                    maxi = max(maxi,count+1)
                count=1
                change=True
        maxi = max(maxi,count)
    return maxi

print(longestSubarray([1,2,3,1,2,4,5,6,7,8,2]))