# 1732. Find the Highest Altitude
**Difficulty:** Easy  
**Language:** Python 3

## Approach
I used a prefix sum to track the altitude at each point.
- Start `prefix` with `0` because the initial altitude is zero.
- Set `sum` to `0` and add each value from `gain`.
- Append each updated altitude to `prefix`.
- Return the maximum altitude using `max(prefix)`.

## Code
```python
class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix = [0]
        sum = 0
        for i in gain:
            sum += i
            prefix.append(sum)
        return max(prefix)
```
## Example
`gain = [-5, 1, 5, 0, -7]`  
`prefix = [0, -5, -4, 1, 1, -6]`  
The highest altitude is `1`.

## Complexity Analysis
- **Time: O(n)** — The loop and `max()` each scan the list once.
- **Space: O(n)** — The prefix list stores `n + 1` altitudes.

## Edge Cases
- All negative gains: Returns `0`, the starting altitude.
- All positive gains: Returns the final altitude.
- All zeroes: Returns `0`.