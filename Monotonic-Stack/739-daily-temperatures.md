````markdown
# 739. Daily Temperatures
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a monotonic stack to find the next warmer day.
- Store day indices in `stack` and initialize `output` with zeroes.
- Loop through each temperature using index `i`.
- If today is warmer than the day on top of the stack, remove that index.
- Set `output[previous] = i - previous` to calculate the waiting days.
- Repeat while today's temperature is warmer than the stack's top.
- Push `i` onto the stack and return `output` after the loop.

## Code
```python
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        n = len(temperatures)
        output = [0] * n
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                previous = stack.pop()
                output[previous] = i - previous
            stack.append(i)
        return output
```
## Example
`[70, 72, 71, 75]` → `[1, 2, 1, 0]`  
Day 1 (72) waits two days for 75. The last day has no warmer day.

## Complexity
**Time: O(n)** — Each index is pushed and popped at most once.  
**Space: O(n)** — The stack and output can each store up to `n` values.
````