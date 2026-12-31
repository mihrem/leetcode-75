# 450. Delete Node in a BST
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursion to delete a node from a Binary Search Tree (BST).

- If `root` is `None`, return `None`.
- If `key < root.val`, search the left subtree.
- If `key > root.val`, search the right subtree.
- If the node has no left child, return its right child.
- If the node has no right child, return its left child.
- If the node has two children, find the smallest node in its right subtree.
- Replace `root.val` with that node's value.
- Delete the replacement node from the right subtree.
- Return the updated `root`.

## Example
For `root = [5, 3, 6, 2, 4, null, 7]` and `key = 3`:
- Find node `3`, which has two children.
- Find the smallest value in its right subtree, which is `4`.
- Replace `3` with `4` and delete the original node `4`.
- The updated tree is `[5, 4, 6, 2, null, null, 7]`.

## Complexity
**Time O(h)** — The search follows the tree's height `h`, including the search for the replacement node.  
**Space O(h)** — The recursive calls use stack space proportional to the tree height.

## Edge Cases

- Empty tree returns `None`.
- Leaf node is removed directly.
- Node with one child is replaced by its child.
- Key not found leaves the tree unchanged.
```