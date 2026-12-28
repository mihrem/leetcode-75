# 643. Maximum Average Subarray I
**Difficulty:** Easy  
**Language:** Python 3

## Approach
I used the sliding window technique to find the maximum average.
- Calculate the sum of the first `k` elements and store it in `total`.
- Set `largest` to the initial sum.
- Slide the window by removing `nums[i-k]` and adding `nums[i]`.
- Update `largest` and return `largest / k`.
## Code
```python
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total = sum(nums[:k])
        largest = total
        for i in range(k, len(nums)):
            total = total - nums[i-k] + nums[i]
            largest = max(largest, total)
        return largest / k
```
## Example
`nums = [1, 12, -5, -6, 50, 3]`, `k = 4`  
Window sums: `2 → 51 → 42`. Maximum average: `51 / 4 = 12.75`.
## Complexity Analysis
- **Time: O(n)** — Each element is processed a constant number of times.
- **Space: O(k)** — `nums[:k]` creates a temporary list of `k` elements.
## Edge Cases
- `k = 1`: Returns the largest element.
- `k = len(nums)`: Returns the average of the entire list.