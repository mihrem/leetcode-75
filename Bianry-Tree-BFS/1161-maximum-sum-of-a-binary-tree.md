# 1161. Maximum Level Sum of a Binary Tree
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursive Depth-First Search (DFS) to calculate the sum of each level.
- Create an empty list called `sums` to store level sums.
- If the current node is empty, return.
- If the level does not exist in `sums`, append 0.
- Add `node.val` to `sums[level]`.
- Recursively visit the left and right children at `level + 1`.
- Use `max(sums)` to find the largest level sum.
- Use `sums.index()` to find its first position and add 1 because levels start at 1.

## Example
For `root = [1, 7, 0, 7, -8]`:
- Level 1: `1`
- Level 2: `7 + 0 = 7`
- Level 3: `7 + (-8) = -1`
- `sums = [1, 7, -1]`
- The maximum sum is `7`, so the function returns `2`.

## Complexity
**Time O(n)** — DFS visits each node once. Finding the maximum and its index takes at most O(n).  
**Space O(h)** — The recursion stack and `sums` list depend on tree height `h`, reaching O(n) in the worst case.

## Edge Cases
- Single node: Returns `1`.
- Equal maximum sums: Returns the smallest level number.
- Negative values: Correctly finds the level with the largest sum.