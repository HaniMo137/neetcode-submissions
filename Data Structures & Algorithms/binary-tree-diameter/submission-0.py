# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDiamDepth(self, root: Optional[TreeNode]):
        if not root:
            return 0, 0
        rdiam, rdepth = self.maxDiamDepth(root.right)
        ldiam, ldepth = self.maxDiamDepth(root.left)
        return max(rdiam, ldiam, rdepth+ldepth), max(rdepth,ldepth)+1
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.maxDiamDepth(root)[0]

        