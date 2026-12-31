# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root):
        sums = []

        def dfs(node, level):
            if not node:
                return

            if level == len(sums):
                sums.append(0)

            sums[level] += node.val

            dfs(node.left, level + 1)
            dfs(node.right, level + 1)

        dfs(root, 0)

        return sums.index(max(sums)) + 1