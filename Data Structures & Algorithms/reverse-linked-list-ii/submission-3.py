# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        
        curr = dummy
        for _ in range(left - 1):
            curr = curr.next
        LEFTPREV = curr
        LEFTNODE = curr.next


        prev = None
        curr = LEFTNODE
        for _ in range(right - left + 1):
            temp = curr.next

            curr.next = prev
            prev = curr
            curr = temp
        RIGHTNEXT = curr
        
        LEFTPREV.next = prev
        LEFTNODE.next = RIGHTNEXT
        return dummy.next