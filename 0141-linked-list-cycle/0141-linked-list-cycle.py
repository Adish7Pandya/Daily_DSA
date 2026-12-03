# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        aslow = head
        afast = head
        
        while afast and afast.next:
            aslow = aslow.next
            afast = afast.next.next

            if aslow == afast:
                return True
        
        return False
        