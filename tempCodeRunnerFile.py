def bulbSwitch(n):
    # nums = [True]*n
    # for i in range(2,n):
    #     for j in range(i,n,i):
    #         if i == 2:
    #             if j%2==0:
    #                 nums[j]=False
    #         else:
    #             nums[j]= not nums[j]
                
    # return sum(nums)
    return int(n**0.5)
print(bulbSwitch(10))