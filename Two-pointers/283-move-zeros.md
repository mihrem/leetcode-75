# 283. Move Zeroes
**Difficulty:** Easy  
**Language:** Python 3

## Approach
I used two pointers, `left` and `right`.
- Start `left` at 0 and `right` at the last index.
- When `nums[left]` is zero, shift elements left and place zero at `right`.
- Decrease `right` after placing the zero.
- Otherwise, increase `left` to check the next element.

## Code
```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        right = len(nums) - 1
        left = 0
        if left == right:
            return nums
        while left < right:
            if nums[left] == 0:
                for i in range(left, right):
                    nums[i] = nums[i + 1]
                nums[right] = 0
                right -= 1
            else:
                left += 1
        return nums
```
## Example
`[0, 1, 0, 3, 12]` → `[1, 0, 3, 12, 0]` → `[1, 3, 12, 0, 0]`

## Complexity Analysis
- **Time: O(n²)** — Shifting can require `n-1 + n-2 + ... + 1` operations.
- **Space: O(1)** — Only a few variables are used.

## Edge Cases
- Empty or single-element list: No changes needed.
- Consecutive zeroes: Keep `left` fixed after shifting to check again.
- All zeroes: Correct result, but repeated shifting is slow.