# 236. Lowest Common Ancestor of a Binary Tree
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursive Depth-First Search (DFS) to find the lowest common ancestor.
- If `root` is `None`, `p`, or `q`, return `root`.
- Recursively search the left and right subtrees.
- If both searches return a node, the current root is the lowest common ancestor.
- Otherwise, return whichever side contains a found node.
- If neither side contains a found node, return `None`.

## Example
For `root = [3, 5, 1, 6, 2, 0, 8]`, `p = 5` and `q = 1`:
- The left search finds node `5`.
- The right search finds node `1`.
- Both searches return nodes, so the function returns node `3`.

## Complexity
**Time O(n)** — In the worst case, the search visits every node once.  
**Space O(h)** — The recursion stack depends on the tree height `h`, reaching O(n) in the worst case.