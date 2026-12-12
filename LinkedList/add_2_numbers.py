# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        head , curr, prev = None, None, None
        carry = 0
        while l1 or l2:
            a, b = 0, 0

            if l1:
                a = l1.val
                l1 = l1.next

            if l2:
                b = l2.val
                l2 = l2.next

            s = (a + b + carry) % 10
            
            if prev is None:
                head = ListNode(s)
                prev = head
            else:
                curr = ListNode(s)
                prev.next = curr
                prev = curr
                
            carry = (a + b + carry) // 10

        if carry == 1:
            prev.next = ListNode(1)

        return head


