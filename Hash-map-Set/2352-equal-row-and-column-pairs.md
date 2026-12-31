# 2352. Equal Row and Column Pairs
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used nested loops to compare each row with every column.
- Initialize `count` to 0.
- Select a row using `grid[i]`.
- Build each column using `grid[j][start]`.
- If the row and column match, increase `count`.
- Return the total number of matching pairs.

## Code
```python
class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        count = 0
        for i in range(len(grid)):
            row = grid[i]
            for start in range(len(grid)):
                column = []
                for j in range(len(grid)):
                    column.append(grid[j][start])
                if row == column:
                    count += 1
        return count
```
## Example
`grid = [[3, 2], [2, 3]]`  
Row `[3, 2]` matches column `[3, 2]`.  
Row `[2, 3]` matches column `[2, 3]`.  
The function returns `2`.

## Complexity Analysis
- **Time: O(n³)** — For each of `n` rows, the code builds and compares `n` columns of length `n`.
- **Space: O(n)** — The temporary `column` list stores `n` elements.

## Edge Cases
- No matching pairs: Returns `0`.
- All elements are identical: Returns `n * n`.