# 199. Binary Tree Right Side View
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursive Depth-First Search (DFS) to find the rightmost node at each depth.
- Create an empty list called `result`.
- Return if the current node is `None`.
- If `depth == len(result)`, add the node's value to `result`.
- Visit the right subtree first, then the left subtree.
- Visiting the right side first ensures the rightmost node is recorded at each depth.
- Return `result` after traversing the tree.

## Example
For `root = [1, 2, 3, null, 5, null, 4]`:
- Depth 0: Add `1`.
- Depth 1: Add `3`.
- Depth 2: Add `4`.
- The result is `[1, 3, 4]`.

## Complexity
**Time O(n)** — Each node is visited once.  
**Space O(h)** — The recursion stack uses space proportional to the tree height `h`, reaching O(n) in the worst case.