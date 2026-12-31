# 700. Search in a Binary Search Tree
**Difficulty:** Easy | **Language:** Python 3

## Approach
I used an iterative approach to search for `val` in the binary search tree.
- Use a `while` loop to traverse the tree.
- If `root.val == val`, return the current node.
- If `val < root.val`, move to the left child.
- Otherwise, move to the right child.
- If the value is not found, return `None`.

## Example
For `root = [4, 2, 7, 1, 3]` and `val = 2`:
- Start at node `4`.
- Since `2 < 4`, move to the left child.
- Node `2` matches the target, so return the node containing `[2, 1, 3]`.

## Complexity
**Time O(h)** — The search follows one branch of the tree, where `h` is the tree height.  
**Space O(1)** — Only the current node reference is needed.

## Edge Cases
- Empty tree returns `None`.
- Target is the root, so it returns immediately.
- Target does not exist, so it returns `None`.