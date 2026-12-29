class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1=set(nums1)
        set2=set(nums2)
        set1_difference1=set1-set2
        set2_difference2=set2-set1
        answer=[list(set1_difference1),list(set2_difference2)]
        return answer

