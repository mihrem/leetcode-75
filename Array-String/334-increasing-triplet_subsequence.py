class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        x=sorted(nums)
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):
                        a=x[i]
                        b=x[j]
                        c=x[k]
            if nums.index(a)<nums.index(b)<nums.index(c):
                return True
        else:
            return False
                