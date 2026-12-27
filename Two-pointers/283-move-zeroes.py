class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        right=len(nums)-1
        left=0
        if left==right:
            return nums
        while left<right:
            if nums[left]==0:
                for i in range (left,right):
                    nums[i]=nums[i+1]
                nums[right]=0
                right-=1
            else:
                left+=1
            
                
        return nums