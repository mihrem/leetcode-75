# 1493. Longest Subarray of 1's After Deleting One Element
**Difficulty:** Medium  
**Language:** Python 3

## Approach
I used the sliding window technique to find the longest subarray after deleting one element.
- Start `left`, `right`, `largest`, and `count` at 0.
- Move `right` forward and count the zeroes.
- If there is more than one zero, move `left` until the window is valid.
- Calculate `current = right - left` to account for deleting one element.
- Update `largest` and return it.

## Code
```python
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        right = 0
        largest = 0
        count = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                count += 1
            while count > 1:
                if nums[left] == 0:
                    count -= 1
                left += 1
            current = right - left
            largest = max(largest, current)
        return largest
```
## Example
`nums = [1, 1, 0, 1, 1, 0, 1]`  
The window `[1, 1, 0, 1, 1]` contains one zero.  
Deleting that zero gives four consecutive ones, so the result is `4`.
## Complexity Analysis
- **Time: O(n)** — Both pointers move forward at most `n` times each.
- **Space: O(1)** — Only a fixed number of variables are used.
## Edge Cases
- All ones: Return `len(nums) - 1` because one element must be deleted.
- All zeroes: Return `0`.
- Single element: Return `0` after deleting it.