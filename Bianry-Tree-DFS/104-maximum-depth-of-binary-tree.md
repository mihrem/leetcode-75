# 104. Maximum Depth of Binary Tree
**Difficulty:** Easy | **Language:** Python 3

## Approach
I used recursion to find the maximum depth of the binary tree.
- If `root` is `None`, return 0 because the tree is empty.
- Recursively calculate the depth of the right subtree.
- Recursively calculate the depth of the left subtree.
- Return `1 + max(right, left)` to include the current node.

## Code
```python
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        right = self.maxDepth(root.right)
        left = self.maxDepth(root.left)
        return 1 + max(right, left)
```
## Example
For `root = [3, 9, 20, null, null, 15, 7]`:
- The left subtree has depth `1` and the right subtree has depth `2`.
- The result is `1 + max(2, 1) = 3`.

## Complexity
**Time: O(n)** — Each node is visited once.
**Space: O(h)** — The recursion stack depends on the tree's height `h`, reaching O(n) in the worst case.