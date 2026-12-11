# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """ O(1) memory """
        slow = head
        fast = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

            if slow is fast:
                return True

        return False

class Solution1:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """ O(n) memory """
        seen = set()
        curr = head

        while curr and curr.next is not None:
            if curr in seen:
                return True
            seen.add(curr)
            curr = curr.next
        return False

