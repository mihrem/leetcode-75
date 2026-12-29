class Solution:
    def longestOnes(self, nums, k):
        left = 0
        count = 0
        largest = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                count += 1

            while count > k:
                if nums[left] == 0:
                    count -= 1
                left += 1

            current = right - left + 1
            largest = max(current, largest)

        return largest