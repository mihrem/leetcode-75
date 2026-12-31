# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root, targetSum):

        def count_from(node, remaining):
            if not node:
                return 0

            remaining -= node.val

            count = 1 if remaining == 0 else 0

            count += count_from(node.left, remaining)
            count += count_from(node.right, remaining)

            return count

        def dfs(node):
            if not node:
                return 0

            count = count_from(node, targetSum)

            count += dfs(node.left)
            count += dfs(node.right)

            return count

        return dfs(root)
        