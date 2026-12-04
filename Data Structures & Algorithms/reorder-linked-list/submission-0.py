# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodes = []
        while head != None:
            nodes.append(head)
            head = head.next
        for i in range(len(nodes)//2):
            nodes[i].next = nodes[len(nodes)-1-i]
            nodes[len(nodes)-1-i].next = nodes[i+1]
        nodes[len(nodes) // 2].next = None