# 1448. Count Good Nodes in Binary Tree
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursion and Depth-First Search (DFS) to count good nodes.
- A node is good if its value is greater than or equal to every value on the path from the root to that node.
- Return 0 if the current node is `None`.
- Compare `node.val` with `max_value` and set `count` to 1 if the node is good.
- Update `max_value` for the next nodes.
- Recursively count good nodes in the left and right subtrees.
- Return the total count.

## Code
```python
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def goodNodeCount(node, max_value):
            if node is None:
                return 0
            count = 0
            if node.val >= max_value:
                count = 1
            max_value = max(max_value, node.val)
            count += goodNodeCount(node.left, max_value)
            count += goodNodeCount(node.right, max_value)
            return count
        return goodNodeCount(root, root.val)
```
## Example
For `root = [3, 1, 4, 3, null, 1, 5]`:
- Good nodes are `3` (root), `4`, and `5`.
- The function returns `3`.

## Complexity
**Time: O(n)** — Each node is visited once.  
**Space: O(h)** — The recursion stack depends on tree height, reaching O(n) in the worst case.
```