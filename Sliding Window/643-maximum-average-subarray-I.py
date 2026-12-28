class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
       total=sum(nums[:k])
       largest=total
       for i in range (k,len(nums)):
           total=total-nums[i-k]+nums[i]
           largest=max(total,largest)
       return largest/k