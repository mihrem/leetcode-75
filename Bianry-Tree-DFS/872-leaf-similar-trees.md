# 872. Leaf-Similar Trees
**Difficulty:** Easy | **Language:** Python 3

## Approach
I used iterative Depth-First Search (DFS) with two stacks to compare the leaf sequences.
- Create `leaves1` and `leaves2` to store leaf values from both trees.
- Initialize `stack1` and `stack2` with their respective roots.
- Use `pop()` to visit each node.
- If a node has no left or right child, add its value to the leaf list.
- Push the right child first, then the left child, to visit leaves from left to right.
- Repeat the same process for the second tree.
- Return `True` if both leaf lists are equal.

## Example
Tree 1 has leaf values `[6, 7, 4, 9, 8]`.  
Tree 2 has leaf values `[6, 7, 4, 9, 8]`.  
Both sequences match, so the function returns `True`.

## Complexity
**Time: O(n + m)** — Each node in both trees is visited once, where `n` and `m` are the tree sizes.  
**Space: O(n + m)** — The stacks and lists store nodes and leaf values in the worst case.

## Edge Cases
- Different leaf values: Returns `False`.
- Same leaves in a different order: Returns `False`.
- Single-node trees: Compare the root values.
```