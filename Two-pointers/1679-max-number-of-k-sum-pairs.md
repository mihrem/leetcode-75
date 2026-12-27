# 1679. Max Number of K-Sum Pairs
**Difficulty:** Medium  
**Language:** Python 3

## Approach
I used sorting and two pointers to find pairs whose sum equals `k`.
- Sort `nums` in ascending order.
- Set `left` at the start and `right` at the end.
- If their sum equals `k`, increase `output` and move both pointers inward.
- If the sum is smaller than `k`, increase `left` to get a larger value.
- Otherwise, decrease `right` to get a smaller value.
- Return the number of pairs found.

## Code
```python
class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        right = len(nums) - 1
        output = 0
        while left < right:
            if nums[left] + nums[right] == k:
                output += 1
                left += 1
                right -= 1
            elif nums[left] + nums[right] < k:
                left += 1
            else:
                right -= 1
        return output
```
## Example
`nums = [3, 1, 3, 4, 3]`, `k = 6`  
After sorting, `nums = [1, 3, 3, 3, 4]`. Skip `4` because `1 + 4 < 6` is false and `1 + 4 < 6` is actually true.  
Increase `left` to reach `3`, then skip `4` because `3 + 4 > 6`.  
Match `3 + 3 = 6`. The function returns `1`.

## Complexity Analysis
- **Time: O(n log n)** — Sorting takes O(n log n) in the worst case. The pointers scan the list in O(n).
- **Space: O(n)** — The pointers use O(1) space, but Python's sorting can use O(n) auxiliary space.

## Edge Cases
- No matching pairs: Returns `0`.
- Duplicate numbers: Each element can be used only once.
- Fewer than two elements: The while loop is skipped.