# 11. Container With Most Water
**Difficulty:** Medium  
**Language:** Python 3

## Approach
I used two pointers, `left` and `right`, to find the maximum water area.
- Start at both ends of the list.
- Calculate the width using `right - left`.
- Use the shorter height to calculate the area.
- Update `max_area` if the current area is larger.
- Move the pointer with the shorter height inward.

## Code
```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0
        while left < right:
            width = right - left
            length = min(height[left], height[right])
            area = width * length
            max_area = max(max_area, area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area
```
## Example
`height = [1, 8, 6, 2, 5, 4, 8, 3, 7]`  
Initially, area = `8 × 1 = 8`. Moving `left` finds the maximum area `6 × 7 = 42`.

## Complexity Analysis
- **Time: O(n)** — Each iteration moves one pointer inward, so at most `n-1` iterations occur.
- **Space: O(1)** — Only a fixed number of variables are used.

## Edge Cases
- Two heights: Calculate the only possible area.
- Equal heights: Move `right` inward.
- Zero height: The current area is zero.