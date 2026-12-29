# 136. Single Number
**Difficulty:** Easy | **Language:** Python 3

## Approach
- I used the XOR (`^`) operator to find the unique number.
- Initialize `value` to 0.
- XOR each number with `value` and update it.
- Duplicate numbers cancel each other out.
- Return the remaining number.

## Code
```python
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        value = 0
        for num in nums:
            output = num ^ value
            value = output
        return output
```
## Complexity
**Time: O(n)** — Each number is visited once.  
**Space: O(1)** — Only two extra variables are used.
## Example
For `[4, 1, 2, 1, 2]`, the duplicate `1`s and `2`s cancel out, leaving `4`.