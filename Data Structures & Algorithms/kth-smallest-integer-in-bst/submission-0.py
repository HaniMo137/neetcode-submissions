# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = [root]
        visited = set()
        res = []
        while stack :
            if stack[-1].left  and not (stack[-1].left in visited):
                stack.append(stack[-1].left)
                continue
            node = stack.pop()
            res.append(node.val)
            visited.add(node)
            if node.right :
                stack.append(node.right)
        return res[k-1]
