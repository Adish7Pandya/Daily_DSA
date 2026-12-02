# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        size = 0 
        curr = head
        while curr:
            size+=1
            curr = curr.next
        middle = size//2
        curr=head # reset the pointer
        for _ in range(middle):
            curr=curr.next
        return curr


        return val
