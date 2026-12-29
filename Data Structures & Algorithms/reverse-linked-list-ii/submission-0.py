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
        ZERO = curr
        ONE = curr.next

        curr = ONE
        for _ in range(right - left + 1):
            curr = curr.next
        FOUR = curr

        prev = None
        curr = ONE
        for _ in range(right - left + 1):
            temp = curr.next

            curr.next = prev
            prev = curr
            curr = temp
            
        
        ZERO.next = prev
        ONE.next = FOUR
        return dummy.next