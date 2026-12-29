class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        value=0
        for num in nums:
            output=num^value
            value=output
        return output