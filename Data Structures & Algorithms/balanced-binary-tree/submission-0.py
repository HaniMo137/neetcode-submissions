# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def HeightBalanced(self, root: Optional[TreeNode]) -> int | bool:
        if not root:
            return 0, True
        rh, rb = self.HeightBalanced(root.right)
        lh, lb = self.HeightBalanced(root.left)
        if not lb or not rb or abs(rh-lh) > 1:
            return max(rh, lh) + 1 , False
        return max(rh, lh)+ 1, True
        
    def isBalanced(self, root: Optional[TreeNode]) -> bool :
        k , b = self.HeightBalanced(root)
        return b
        