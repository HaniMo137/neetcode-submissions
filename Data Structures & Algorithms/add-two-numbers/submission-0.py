# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def getnumber(head : Optional[ListNode]) -> int:
            m = 0
            nb = 0
            while head:
                nb += head.val*pow(10,m)
                head = head.next
                m += 1
            return nb
        def getllist(nb: int) -> Optional[ListNode]:
            snb = list(str(nb))[::-1]
            nodes = []
            for c in snb :
                nodes.append(ListNode(int(c)))
            for i in range(len(nodes)-1):
                nodes[i].next = nodes[i+1]
            return nodes[0]
        return getllist(getnumber(l1)+getnumber(l2))



