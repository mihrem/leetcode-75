# 238. Product of Array Except Self
**Difficulty:** Medium  
**Language:** Python 3

## Approach
I used prefix and suffix products to calculate the result without division.
- Initialize `final_list` with ones and `prefix` with 1.
- Traverse from left to right, storing the product of previous elements.
- Update `prefix` by multiplying it by `nums[i]`.
- Traverse from right to left using `sufix`, starting at 1.
- Multiply each stored value by `sufix`, then update `sufix`.
- Return `final_list`.

## Code
```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        final_list = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            final_list[i] = prefix
            prefix *= nums[i]
        sufix = 1
        for i in range(len(nums) - 1, -1, -1):
            final_list[i] *= sufix
            sufix *= nums[i]
        return final_list
```

## Example
`nums = [1, 2, 3, 4]`  
After the prefix loop: `[1, 1, 2, 6]`  
After the suffix loop: `[24, 12, 8, 6]`

## Complexity Analysis
- **Time: O(n)** — Both loops visit each element once.
- **Space: O(1) auxiliary** — Only a few variables are used besides the output list.
- **Output space: O(n)** — The result stores one value per element.

## Edge Cases
- One zero: Only the result at the zero's index can be non-zero.
- Multiple zeroes: Every result is zero.
- Negative numbers: Multiplication handles the signs automatically.