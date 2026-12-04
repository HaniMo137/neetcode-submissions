"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head == None:
            return None
        cplist = []
        ocmap = {}
        while head != None:
            node = Node(head.val,None,head.random)
            cplist.append(node)
            ocmap[head] = node
            head = head.next
        for i in range(len(cplist)-1):
            cplist[i].next = cplist[i+1]
        for i in range(len(cplist)):
            if cplist[i].random :
                cplist[i].random = ocmap[cplist[i].random]
        return cplist[0]

        
        