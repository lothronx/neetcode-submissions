# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        carry = digit = 0

        while l1 and l2:
            carry, digit = divmod(l1.val + l2.val + carry, 10)
            tail.next = ListNode(digit, None)
            tail = tail.next
            l1 = l1.next
            l2 = l2.next

        while l1:
            carry, digit = divmod(l1.val + carry, 10)
            tail.next = ListNode(digit, None)
            tail = tail.next
            l1 = l1.next
        
        while l2:
            carry, digit = divmod(l2.val + carry, 10)
            tail.next = ListNode(digit, None)
            tail = tail.next
            l2 = l2.next
        
        if carry:
            tail.next = ListNode(carry, None)
        
        return dummy.next
        