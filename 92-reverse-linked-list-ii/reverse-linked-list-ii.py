# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        dummy = ListNode(0, head)
        leftPrev = dummy
        for i in range(left - 1):
            leftPrev = leftPrev.next
        
        cur = leftPrev.next
        prev = None
        for i in range(0, right - left + 1):
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        
        leftPrev.next.next = cur
        leftPrev.next = prev
        return dummy.next
            