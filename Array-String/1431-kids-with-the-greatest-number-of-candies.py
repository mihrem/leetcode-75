class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        largest=max(candies)
        result=[]
        for i in range(len(candies)):
            if candies[i]+ extraCandies >= largest:
                result.append(bool(1))
            else:
                result.append(bool(0))
            return result