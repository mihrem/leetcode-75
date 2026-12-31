# 1004. Max Consecutive Ones III
**Difficulty:** Medium  
**Language:** Python 3

## Approach
I used a sliding window to find the longest sequence of ones after flipping at most `k` zeroes.
- Start `left`, `count`, and `largest` at 0.
- Move `right` through the list and count zeroes.
- If `count > k`, shrink the window from the left.
- Calculate the window size and update `largest`.

## Code
```python
class Solution:
    def longestOnes(self, nums, k):
        left = count = largest = 0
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
```
## Example
`nums = [1, 0, 1, 1, 0]`, `k = 1`  
The longest valid window is `[1, 0, 1, 1]`, with length `4`.

## Complexity Analysis
- **Time: O(n)** — Both pointers move forward at most `n` times each.
- **Space: O(1)** — Only a few variables are used.

## Edge Cases
- `k = 0`: Find the longest consecutive sequence of ones.
- All ones: Return the length of the list.