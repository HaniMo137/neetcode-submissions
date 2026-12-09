# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode], max= None, min = None) -> bool:
        if not root :
            return True
        if max != None :
            if root.val >= max :
                return False
        if min != None :
            if root.val <= min:
                return False
        if self.isValidBST(root.left,root.val,min) and self.isValidBST(root.right,max,root.val) :
            return True
        return False

        