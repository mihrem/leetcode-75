class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix=[0]
        sum=0
        for i in gain:
            sum+=i
            prefix.append(sum)
        return max(prefix)