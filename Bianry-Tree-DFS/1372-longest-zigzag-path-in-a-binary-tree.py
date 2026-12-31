# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root):

        def dfs(node, left, right):
            if not node:
                return 0

            longest = max(left, right)

            longest = max(longest, dfs(node.left, right + 1, 0))
            longest = max(longest, dfs(node.right, 0, left + 1))

            return longest

        return dfs(root, 0, 0)
        