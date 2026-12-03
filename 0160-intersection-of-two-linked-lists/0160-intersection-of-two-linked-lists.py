# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        
        currA = headA
        currB = headB
        a = set()
        while currA :
            a.add(currA)
            currA = currA.next
        while currB:
            if currB in a:
                return currB
            else:
                currB = currB.next
            
        return None