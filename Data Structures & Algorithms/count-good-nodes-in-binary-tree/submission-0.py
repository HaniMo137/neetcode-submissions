# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode, max = -100) -> int:
        if not root:
            return 0
        if not max :
            max = -100
        if root.val >= max :
            return self.goodNodes(root.right,root.val) + self.goodNodes(root.left,root.val) + 1
        return self.goodNodes(root.right,max) + self.goodNodes(root.left,max)
        