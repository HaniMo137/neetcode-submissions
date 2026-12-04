# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        nodes = []
        while head != None :
            nodes.append(head)
            head = head.next
        if len(nodes) == 1:
            return None
        if n == len(nodes):
            return nodes[1]
        nodes[-n-1].next = nodes[-n].next
        return nodes[0]