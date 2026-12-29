# 338. Counting Bits
**Difficulty:** Easy | **Language:** Python 3
## Approach
- Create `output` with `n + 1` zeroes.
- Loop from 1 to `n`. Use `i >> 1` to remove the last binary bit and `i & 1` to get that bit.
- Add the removed bit to the previously calculated count.
## Code
```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        output = [0] * (n + 1)
        for i in range(1, n + 1):
            output[i] = output[i >> 1] + (i & 1)
        return output
```
## Complexity
**Time: O(n)** — Each number is processed once. **Space: O(n)** — The output list stores `n + 1` counts.
## Example
For `n = 4`, return `[0, 1, 1, 2, 1]`.