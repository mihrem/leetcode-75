# 724. Find Pivot Index
**Difficulty:** Easy  
**Language:** Python 3

## Approach
I used prefix sums to compare the sums on both sides of each index.
- Initialize `left_sum` to 0 and calculate `total` using `sum(nums)`.
- Loop through each index and calculate `right_sum = total - left_sum - nums[i]`.
- If both sums are equal, return the current index.
- Otherwise, add `nums[i]` to `left_sum` and continue.
- Return `-1` if no pivot index is found.

## Code
```python
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_sum = 0
        total = sum(nums)
        for i in range(len(nums)):
            right_sum = total - left_sum - nums[i]
            if right_sum == left_sum:
                return i
            left_sum += nums[i]
        return -1
```
## Example
`nums = [1, 7, 3, 6, 5, 6]`, `total = 28`  
At index `3`, `left_sum = 11` and `right_sum = 28 - 11 - 6 = 11`.  
Both sums are equal, so the function returns `3`.

## Complexity Analysis
- **Time: O(n)** — Calculating the total and checking each index take linear time.
- **Space: O(1)** — Only a few variables are used.

## Edge Cases
- Single element: Returns `0` because both sides have a sum of zero.
- No pivot index: Returns `-1`.
- Multiple pivot indices: Returns the first one.