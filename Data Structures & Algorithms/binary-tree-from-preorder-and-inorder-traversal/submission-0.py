# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        in_indx = {k: i for i, k in enumerate(inorder)}
        r_ind = 0
        def find_root(left: int, right: int) -> Optional[TreeNode]:
            nonlocal r_ind
            if left > right:
                return None
            root_val = preorder[r_ind]
            r_ind += 1
            root = TreeNode(root_val)
            mid = in_indx[root_val]
            root.left = find_root(left,mid-1)
            root.right = find_root(mid+1, right)
            return root
        return find_root(0,len(preorder)-1)
