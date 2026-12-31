# 1372. Longest ZigZag Path in a Binary Tree
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursive Depth-First Search (DFS) to find the longest ZigZag path.
- `left` and `right` track the path lengths ending with a left or right move.
- If `node` is empty, return 0.
- Set `longest` to `max(left, right)`.
- Moving left extends the right-ending path and resets `right` to 0.
- Moving right extends the left-ending path and resets `left` to 0.
- Return the largest path length found across both subtrees.

## Example
For a path `root → left → right → left`, the ZigZag length is `3`.
Each move changes direction, so the path keeps growing.

## Complexity
**Time O(n)** — Each node is visited once.  
**Space O(h)** — The recursion stack depends on the tree height `h`, reaching O(n) in the worst case.