class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        final_list=[1]*len(nums)
        prefix=1
        for i in range(len(nums)):
            final_list[i]=prefix
            prefix*=nums[i]
        sufix=1
        for i in range(len(nums)-1,-1,-1):
            final_list[i]*=sufix
            sufix*=nums[i]
        return final_list