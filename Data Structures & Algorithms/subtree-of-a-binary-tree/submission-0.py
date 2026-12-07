# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q :
            return True
        if not p or not q:
            return False
        if p.val != q.val :
            return False
        if self.isSameTree(p.right,q.right) and self.isSameTree(p.left,q.left):
            return True
        return False   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        if not self.isSameTree(root, subRoot):
            if self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot):
                return True
            return False
        return True
        