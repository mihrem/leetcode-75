# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1, root2):
        leaves1 = []
        leaves2 = []

        stack1 = [root1]
        stack2 = [root2]

        while stack1:
            node = stack1.pop()

            if node.left is None and node.right is None:
                leaves1.append(node.val)

            if node.right:
                stack1.append(node.right)
            if node.left:
                stack1.append(node.left)

        while stack2:
            node = stack2.pop()

            if node.left is None and node.right is None:
                leaves2.append(node.val)

            if node.right:
                stack2.append(node.right)
            if node.left:
                stack2.append(node.left)

        return leaves1 == leaves2