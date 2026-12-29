class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left=0
        right=0
        largest=0
        count=0
        for right in range(len(nums)):
            if nums[right]==0:
                count+=1
            while count>1:
                if nums[left]==0:
                    count-=1
                left+=1
            current=right-left
            largest=max(largest,current)
        return largest
